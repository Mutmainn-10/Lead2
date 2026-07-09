#!/usr/bin/env python3
"""
Claude-powered lead scoring and outreach generator for photography businesses.

Input:  CSV of prospect businesses.
Output: CSV with fit score, angle, personalized first message, and follow-ups.
"""

import argparse
import csv
import json
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path


ANTHROPIC_URL = "https://api.anthropic.com/v1/messages"
ANTHROPIC_VERSION = "2023-06-01"


OUTPUT_FIELDS = [
    "business_name",
    "contact_name",
    "contact_email",
    "website",
    "instagram",
    "location",
    "category",
    "fit_score",
    "priority",
    "personalization_angle",
    "pain_point",
    "first_message_subject",
    "first_message",
    "follow_up_1",
    "follow_up_2",
    "follow_up_3",
    "do_not_contact_reason",
]


def load_json(path):
    with open(path, "r", encoding="utf-8") as handle:
        return json.load(handle)


def read_leads(path):
    with open(path, "r", encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def write_output(path, rows):
    with open(path, "w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=OUTPUT_FIELDS)
        writer.writeheader()
        writer.writerows(rows)


def build_prompt(config, lead):
    business = config["photography_business"]
    campaign = config["campaign"]
    filters = config.get("lead_filters", {})

    return f"""
You are a practical lead generation assistant for a photography business.

Photography business:
{json.dumps(business, indent=2)}

Lead filters:
{json.dumps(filters, indent=2)}

Campaign:
{json.dumps(campaign, indent=2)}

Prospect lead:
{json.dumps(lead, indent=2)}

Return only valid JSON with this exact schema:
{{
  "fit_score": 0-100,
  "priority": "high" | "medium" | "low" | "do_not_contact",
  "personalization_angle": "specific reason this business may care about better photography",
  "pain_point": "likely visual marketing gap, using only the provided lead data",
  "first_message_subject": "short email subject if channel is email, otherwise empty string",
  "first_message": "personalized first outreach message under 120 words",
  "follow_up_1": "friendly follow-up under 80 words",
  "follow_up_2": "value-add follow-up under 80 words",
  "follow_up_3": "polite break-up follow-up under 70 words",
  "do_not_contact_reason": "empty unless priority is do_not_contact"
}}

Rules:
- Do not invent facts about the prospect.
- If there is no email, still create outreach copy for DM unless the lead is a bad fit.
- Keep messages specific, human, and compliant.
- Do not imply an existing relationship.
- Do not use pressure tactics, fake scarcity, or exaggerated claims.
""".strip()


def call_claude(api_key, model, prompt, max_tokens=1400):
    body = {
        "model": model,
        "max_tokens": max_tokens,
        "messages": [{"role": "user", "content": prompt}],
    }
    request = urllib.request.Request(
        ANTHROPIC_URL,
        data=json.dumps(body).encode("utf-8"),
        headers={
            "x-api-key": api_key,
            "anthropic-version": ANTHROPIC_VERSION,
            "content-type": "application/json",
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(request, timeout=90) as response:
            payload = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        details = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"Claude API error {exc.code}: {details}") from exc

    text_blocks = [
        item.get("text", "")
        for item in payload.get("content", [])
        if item.get("type") == "text"
    ]
    return "\n".join(text_blocks).strip()


def parse_json_response(text):
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        start = text.find("{")
        end = text.rfind("}")
        if start >= 0 and end > start:
            return json.loads(text[start : end + 1])
        raise


def merge_result(lead, result):
    row = {field: "" for field in OUTPUT_FIELDS}
    for field in lead:
        if field in row:
            row[field] = lead.get(field, "")
    for field in OUTPUT_FIELDS:
        if field in result:
            row[field] = result.get(field, "")
    return row


def run(config_path, leads_path, output_path, limit=None, sleep_seconds=1.0):
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        raise RuntimeError("Set ANTHROPIC_API_KEY before running this script.")

    config = load_json(config_path)
    leads = read_leads(leads_path)
    if limit:
        leads = leads[:limit]

    model = config.get("model", "claude-sonnet-5")
    rows = []

    for index, lead in enumerate(leads, start=1):
        name = lead.get("business_name") or f"lead {index}"
        print(f"[{index}/{len(leads)}] Scoring and writing outreach for {name}...")
        prompt = build_prompt(config, lead)
        text = call_claude(api_key, model, prompt)
        result = parse_json_response(text)
        rows.append(merge_result(lead, result))
        if index < len(leads):
            time.sleep(sleep_seconds)

    write_output(output_path, rows)
    print(f"Done. Wrote {len(rows)} rows to {output_path}")


def main():
    parser = argparse.ArgumentParser(
        description="Generate Claude-personalized lead outreach for a photography business."
    )
    parser.add_argument("--config", default="config.json", help="Path to config JSON.")
    parser.add_argument("--leads", default="leads.csv", help="Path to input leads CSV.")
    parser.add_argument("--output", default="campaign_output.csv", help="Path to output CSV.")
    parser.add_argument("--limit", type=int, help="Optional number of leads to process.")
    parser.add_argument(
        "--sleep",
        type=float,
        default=1.0,
        help="Seconds to wait between API calls.",
    )
    args = parser.parse_args()

    try:
        run(
            Path(args.config),
            Path(args.leads),
            Path(args.output),
            limit=args.limit,
            sleep_seconds=args.sleep,
        )
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
