# Make.com Scenario Guide

This replaces the optional n8n outline with Make.com scenario steps for the same Claude-powered photography promotion system.

Use Make to generate drafts and review queues. Do not blindly auto-post to Reddit or mass-message prospects.

## Scenario 1: Lead Scoring and Outreach Drafts

Purpose: read prospect rows from Google Sheets, ask Claude to score each lead, write personalized outreach, then save the result back to the sheet.

### Recommended Google Sheet columns

Create a sheet named `Photography Leads` with these columns:

```text
business_name
contact_name
contact_email
website
instagram
location
category
notes
fit_score
priority
personalization_angle
pain_point
first_message_subject
first_message
follow_up_1
follow_up_2
follow_up_3
do_not_contact_reason
review_status
```

Set `review_status` to `new` for rows you want Make to process.

### Modules

1. **Scheduler**
   - Run once per day, once per week, or manually while testing.

2. **Google Sheets: Search Rows**
   - Spreadsheet: your lead sheet.
   - Sheet: `Photography Leads`.
   - Filter/search condition: `review_status` equals `new`.
   - Limit: start with `5` while testing.

3. **Iterator**
   - Iterate through the rows returned by Google Sheets if Make bundles them together.

4. **HTTP: Make a request**
   - Method: `POST`
   - URL: `https://api.anthropic.com/v1/messages`
   - Headers:

```text
x-api-key: YOUR_ANTHROPIC_API_KEY
anthropic-version: 2023-06-01
content-type: application/json
```

   - Body type: `Raw`
   - Content type: `JSON application/json`
   - Request content:

```json
{
  "model": "claude-sonnet-5",
  "max_tokens": 1400,
  "messages": [
    {
      "role": "user",
      "content": "You are a lead generation assistant for a photography business. Score this lead and write outreach. Return only valid JSON with these fields: fit_score, priority, personalization_angle, pain_point, first_message_subject, first_message, follow_up_1, follow_up_2, follow_up_3, do_not_contact_reason. Business context: Studio Name, Atlanta GA, brand photography for local businesses, offer is a 30-minute brand photo audit plus mini shoot package, tone warm and specific. Lead: business_name={{business_name}}, contact_name={{contact_name}}, email={{contact_email}}, website={{website}}, instagram={{instagram}}, location={{location}}, category={{category}}, notes={{notes}}."
    }
  ]
}
```

Replace the business context with your real studio details, or map it from a separate Google Sheet row.

5. **JSON: Parse JSON**
   - JSON string: map Claude's text response from the HTTP module, usually `content[1].text` or the visible `content[].text` field Make exposes.
   - Data structure fields:
     - `fit_score` number
     - `priority` text
     - `personalization_angle` text
     - `pain_point` text
     - `first_message_subject` text
     - `first_message` text
     - `follow_up_1` text
     - `follow_up_2` text
     - `follow_up_3` text
     - `do_not_contact_reason` text

6. **Google Sheets: Update a Row**
   - Row ID: map the original row number/ID from the Search Rows module.
   - Map Claude's parsed fields into the matching columns.
   - Set `review_status` to `needs_review`.

7. **Optional Filter**
   - Continue only if `priority` is `high` or `medium`.

8. **Optional Gmail/CRM: Create Draft**
   - Create a draft, task, or CRM note.
   - Keep sending manual until you trust the workflow and legal/compliance requirements are handled.

## Scenario 2: Instagram and Reddit Content Calendar

Purpose: generate a weekly social content calendar using Claude, save drafts to a review sheet, and then schedule approved Instagram content manually or with a scheduler.

### Recommended Google Sheet columns

Create a sheet named `Social Drafts` with these columns:

```text
publish_date
platform
format
content_pillar
hook
caption_or_post
visual_brief
hashtags
cta
reddit_subreddit
reddit_title
compliance_notes
review_status
asset_status
posted_url
```

### Modules

1. **Scheduler**
   - Run every Monday morning.

2. **Tools: Set Variable** or **Google Sheets: Get a Row**
   - Store your studio context, offer, city, content pillars, Instagram handle, and target subreddits.

3. **HTTP: Make a request**
   - Method: `POST`
   - URL: `https://api.anthropic.com/v1/messages`
   - Headers:

```text
x-api-key: YOUR_ANTHROPIC_API_KEY
anthropic-version: 2023-06-01
content-type: application/json
```

   - Body type: `Raw`
   - Content type: `JSON application/json`
   - Request content:

```json
{
  "model": "claude-sonnet-5",
  "max_tokens": 4000,
  "messages": [
    {
      "role": "user",
      "content": "Create a 1-week Instagram and Reddit content calendar for a photography business. Return only valid JSON as an array. Each item must include publish_date, platform, format, content_pillar, hook, caption_or_post, visual_brief, hashtags, cta, reddit_subreddit, reddit_title, compliance_notes. Business: brand photography for local businesses in Atlanta GA. Goal: book discovery calls. Instagram: 4 posts/week. Reddit: 2 helpful community-first posts/week. Use Reddit carefully: helpful first, no spam, check subreddit rules before posting."
    }
  ]
}
```

4. **JSON: Parse JSON**
   - Parse Claude's returned array.

5. **Iterator**
   - Iterate through each calendar item from the parsed JSON array.

6. **Google Sheets: Add a Row**
   - Add every draft to `Social Drafts`.
   - Set `review_status` to `needs_review`.
   - Set `asset_status` to `needs_asset`.

7. **Optional Router**
   - Instagram route: send approved rows later to Buffer, Later, Metricool, Hootsuite, or Meta Business Suite.
   - Reddit route: create a manual task only. Read subreddit rules before posting.

## Scenario 3: Approval Queue

Purpose: keep Make from publishing unreviewed content.

### Modules

1. **Google Sheets: Search Rows**
   - Search `Social Drafts` where `review_status` equals `approved`.

2. **Router**
   - Route Instagram rows to your scheduler.
   - Route Reddit rows to a task manager or Slack/Email reminder.

3. **Scheduler or Task App**
   - Instagram: schedule after the image/video asset is attached.
   - Reddit: create a task with title, body, subreddit, and compliance notes.

4. **Google Sheets: Update a Row**
   - Set `review_status` to `scheduled` or `posted`.
   - Add `posted_url` after publishing.

## Important Make.com Notes

- In Make, module output fields may appear with numeric indexes. Claude's response text is inside the HTTP response body under `content`, then the first text object.
- If the JSON parser fails, add a short cleanup step or tell Claude more strongly: `Return only valid JSON. No markdown. No explanation.`
- Test with low limits first so you do not burn API credits.
- Store API keys in Make connections, variables, or vault features when available instead of pasting keys into visible text fields.
- Keep Reddit posting manual. It is safer and more effective.

## Useful Make Docs

- Make HTTP/tools docs: https://help.make.com/tools
- Make Google Sheets app docs: https://apps.make.com/google-sheets
- Make templates: https://www.make.com/en/templates
