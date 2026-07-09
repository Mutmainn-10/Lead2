# Claude Lead Generation Automation for Photography Businesses

This kit turns a raw prospect list into a prioritized outreach campaign for a photography business. It uses Claude to score each lead, identify a likely visual-marketing pain point, and write personalized first-touch and follow-up messages.

It also includes an Instagram and Reddit promotion workflow that generates a review-ready social content calendar with captions, Reddit post drafts, hooks, visual briefs, hashtags, and compliance notes.

## What it automates

1. Reads a CSV of potential clients such as boutiques, gyms, restaurants, event planners, venues, agents, and local brands.
2. Sends each lead to Claude with your studio positioning, offer, niche, and outreach rules.
3. Produces a campaign CSV with:
   - fit score
   - priority level
   - personalization angle
   - likely pain point
   - first email or DM
   - three follow-up messages
   - do-not-contact reason when a lead is a poor fit

## Files

- `leadgen_claude.py` - the automation script.
- `social_content_claude.py` - Claude-powered Instagram and Reddit calendar generator.
- `config.example.json` - edit this with your photography business details.
- `leads_template.csv` - prospect list template.
- `social_platform_playbook.md` - practical playbook for Instagram and Reddit promotion.
- `make_com_scenario_guide.md` - Make.com scenarios for lead outreach, social drafts, and approval queues.

## Setup

1. Copy `config.example.json` to `config.json`.
2. Edit `config.json` with your studio name, city, niche, offer, portfolio URL, and booking URL.
3. Copy `leads_template.csv` to `leads.csv`.
4. Add your leads to `leads.csv`.
5. Set your Claude API key:

PowerShell:

```powershell
$env:ANTHROPIC_API_KEY="your_api_key_here"
```

macOS/Linux:

```bash
export ANTHROPIC_API_KEY="your_api_key_here"
```

6. Run the automation:

```bash
python leadgen_claude.py --config config.json --leads leads.csv --output campaign_output.csv
```

Test only the first 3 leads:

```bash
python leadgen_claude.py --config config.json --leads leads.csv --output campaign_output.csv --limit 3
```

## Generate Instagram and Reddit promotion content

After editing `config.json`, run:

```bash
python social_content_claude.py --config config.json --output social_content_calendar.csv --weeks 4
```

This creates a CSV of Instagram and Reddit content drafts. Review every item before posting.

For Instagram, schedule approved posts through Meta Business Suite, Buffer, Later, Metricool, Hootsuite, or your preferred scheduler.

For Reddit, post manually after reading the target subreddit's rules. Reddit promotion works best when you contribute helpful comments and posts far more often than you promote yourself.

## Make.com no-code version

Use `make_com_scenario_guide.md` if you want the workflow in Make.com instead of Python. It includes:

- Google Sheets lead scoring scenario
- Claude HTTP request setup
- JSON parsing and field mapping
- Instagram and Reddit content calendar scenario
- approval queue so content stays human-reviewed

## Recommended lead sources

Use legitimate, consent-conscious lead sources:

- your existing inquiry list
- local chamber of commerce directory
- event/vendor directories
- Google Maps leads you manually export
- Instagram profiles you manually qualify
- past clients and referral partners
- wedding venue, planner, realtor, restaurant, salon, gym, and boutique lists

Avoid scraping private data, sending misleading bulk messages, or contacting people who opted out.

## Best photography niches to start with

- Brand photography for local service businesses
- Restaurant menu and social content shoots
- Fitness studio launch or seasonal campaign shoots
- Realtor headshots and listing media
- Boutique lookbook and product lifestyle shoots
- Venue/vendor portfolio refresh packages
- Event planner content partnerships

## Workflow

Use this weekly:

1. Add 25-50 leads to `leads.csv`.
2. Run the script.
3. Review `campaign_output.csv`.
4. Remove weak leads and edit anything that sounds too generic.
5. Send only the best-fit messages manually or through your CRM.
6. Schedule follow-ups for 3, 7, and 14 days after the first message.

## Suggested email subject patterns

- `Quick photo idea for {{business_name}}`
- `Brand photos for {{business_name}}`
- `A small content idea`
- `Photography idea for your next campaign`

## Compliance notes

This is designed as an assistive workflow, not a spam engine. Review every message before sending, include opt-out language where required, and follow local email, SMS, platform, and privacy rules.

For social media, avoid automated spam, repetitive posting, fake engagement, scraping, or mass messaging. Use Claude to draft and organize content, then publish only after human review.

## Claude API notes

The script uses Anthropic's Messages API:

- endpoint: `https://api.anthropic.com/v1/messages`
- auth header: `x-api-key`
- version header: `anthropic-version: 2023-06-01`
- default model: `claude-sonnet-5`

You can change the model in `config.json`.
