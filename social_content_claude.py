#!/usr/bin/env python3
"""
Generate Instagram and Reddit promotion content with Claude.

This creates review-ready content, not automatic posting. Review platform rules,
community rules, claims, hashtags, and links before publishing.
"""

import argparse
import csv
import json
import os
import sys
import urllib.error
import urllib.request
from datetime import date, timedelta
from pathlib import Path


ANTHROPIC_URL = "https://api.anthropic.com/v1/messages"
ANTHROPIC_VERSION = "2023-06-01"

FIELDS = [
    "publish_date",
    "platform",
    "format",
    "content_pillar",
    "hook",
    "caption_or_post",
    "visual_brief",
    "hashtags",
    "cta",
    "reddit_subreddit",
    "reddit_title",
    "compliance_notes",
]


def load_json(path):
    with open(path, "r", encoding="utf-8") as handle:
        return json.load(handle)


def call_claude(api_key, model, prompt, max_tokens=4000):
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
        with urllib.request.urlopen(request, timeout=120) as response:
            payload = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        details = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"Claude API error {exc.code}: {details}") from exc

    return "\n".join(
        item.get("text", "")
        for item in payload.get("content", [])
        if item.get("type") == "text"
    ).strip()


def parse_json_array(text):
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        start = text.find("[")
        end = text.rfind("]")
        if start >= 0 and end > start:
            return json.loads(text[start : end + 1])
        raise


def build_prompt(config, start_date, weeks):
    business = config["photography_business"]
    social = config["social_promotion"]
    total_instagram = int(social["instagram"].get("weekly_posts", 4)) * weeks
    total_reddit = int(social["reddit"].get("weekly_posts", 2)) * weeks

    return f"""
You are a social media strategist for a photography business.

Business:
{json.dumps(business, indent=2)}

Social promotion strategy:
{json.dumps(social, indent=2)}

Create a {weeks}-week social promotion calendar starting on {start_date}.
Generate exactly {total_instagram} Instagram items and exactly {total_reddit} Reddit items.

Return only valid JSON as an array. Every item must use this schema:
{{
  "publish_date": "YYYY-MM-DD",
  "platform": "instagram" | "reddit",
  "format": "reel" | "carousel" | "story" | "single_image" | "reddit_text_post" | "reddit_comment_prompt",
  "content_pillar": "one of the content pillars",
  "hook": "short opening hook",
  "caption_or_post": "full caption, post body, or comment prompt",
  "visual_brief": "specific photo/video asset to capture or select",
  "hashtags": "Instagram hashtags only; empty for Reddit",
  "cta": "platform-appropriate call to action",
  "reddit_subreddit": "target subreddit for Reddit items only; empty for Instagram",
  "reddit_title": "Reddit title only; empty for Instagram",
  "compliance_notes": "short review note before publishing"
}}

Rules for Instagram:
- Include a mix of educational posts, portfolio posts, BTS, and conversion posts.
- Keep captions readable and specific.
- Do not overstuff hashtags.
- Do not claim results you cannot verify.

Rules for Reddit:
- Make Reddit content helpful first and promotional second.
- Do not ask for upvotes.
- Do not use clickbait or all-caps titles.
- Mention the business only when the post is explicitly framed as experience or when the subreddit allows it.
- Add a note to check each subreddit's rules before posting.
""".strip()


def write_csv(path, rows):
    with open(path, "w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        for row in rows:
            writer.writerow({field: row.get(field, "") for field in FIELDS})


def run(config_path, output_path, weeks):
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        raise RuntimeError("Set ANTHROPIC_API_KEY before running this script.")

    config = load_json(config_path)
    model = config.get("model", "claude-sonnet-5")
    start = date.today() + timedelta(days=1)
    prompt = build_prompt(config, start.isoformat(), weeks)
    text = call_claude(api_key, model, prompt)
    rows = parse_json_array(text)
    write_csv(output_path, rows)
    print(f"Done. Wrote {len(rows)} social content rows to {output_path}")


def main():
    parser = argparse.ArgumentParser(
        description="Generate Claude-powered Instagram and Reddit promotion calendars."
    )
    parser.add_argument("--config", default="config.json", help="Path to config JSON.")
    parser.add_argument(
        "--output",
        default="social_content_calendar.csv",
        help="Path to output social content CSV.",
    )
    parser.add_argument("--weeks", type=int, default=4, help="Number of weeks to plan.")
    args = parser.parse_args()

    try:
        run(Path(args.config), Path(args.output), args.weeks)
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
