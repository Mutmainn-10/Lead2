# Social Promotion Playbook: Instagram + Reddit

This adds a social promotion layer to the Claude lead generation kit. The goal is to promote a photography business without sounding like a bulk-marketing account.

## Recommended automation shape

Use Claude to create drafts, not to auto-post blindly:

1. Generate a weekly or monthly content calendar.
2. Review every caption, Reddit post, title, and CTA.
3. Add real photos, reels, carousels, behind-the-scenes clips, or portfolio images.
4. Schedule approved Instagram posts in a social scheduler.
5. Post Reddit content manually after checking each subreddit's rules.
6. Track replies, DMs, comments, and bookings.

## New script

Run:

```bash
python social_content_claude.py --config config.json --output social_content_calendar.csv --weeks 4
```

The output CSV includes:

- platform
- format
- hook
- caption or Reddit post body
- visual brief
- hashtags
- CTA
- subreddit
- Reddit title
- compliance notes

## Instagram strategy

Best content types for photography promotion:

- **Reels:** quick before/after edits, shoot-day BTS, posing tips, content-day transformations.
- **Carousels:** "5 photos every restaurant needs", "brand shoot shot list", "what to bring to a headshot session".
- **Stories:** availability, polls, Q&A, recent shoot previews, client reactions.
- **Single image posts:** strongest portfolio pieces with a short story about the business problem solved.

Suggested weekly rhythm:

- Monday: educational carousel
- Wednesday: BTS reel
- Friday: portfolio/client result post
- Sunday: soft CTA story or booking reminder

Instagram CTAs:

- "DM 'PHOTOS' and I will send the mini shoot info."
- "Book through the profile link."
- "Send your website and I will suggest 3 photo ideas."

## Reddit strategy

Reddit should be community-first. Use it for useful advice, feedback, and conversation, not repetitive promotion.

Good Reddit post angles:

- "I photograph small businesses. Here are 5 photo mistakes I see on restaurant websites."
- "Happy to review a few homepage photos for local business owners."
- "What photos actually helped your service business get more inquiries?"
- "Behind the scenes: what a brand photo shoot day usually includes."

Avoid:

- asking for upvotes
- dropping the same link in many communities
- posting only your own portfolio
- ignoring subreddit rules
- scraping users or messaging people in bulk

Use a rough 9:1 ratio: contribute around nine genuinely helpful comments/posts for every one self-promotional post.

## Make.com or scheduler workflow

1. **Schedule Trigger** - weekly.
2. **Read config** - from Google Sheets, Airtable, or a static JSON value.
3. **HTTP Request to Claude** - generate content calendar JSON.
4. **Parse JSON** - normalize rows.
5. **Google Sheets/Airtable** - store drafts.
6. **Human review** - approve, edit, reject.
7. **Instagram scheduler** - Buffer, Later, Metricool, Hootsuite, or Meta Business Suite.
8. **Reddit manual queue** - post only after subreddit-specific rule review.

## Safety checklist before publishing

- Does this post provide standalone value?
- Is the claim true and verifiable?
- Are client names, faces, and locations approved for use?
- Does the subreddit allow self-promotion?
- Does the Instagram post have the correct asset and CTA?
- Is there an easy way for someone to book, DM, or ask a question?

## Useful policy and API links

- Reddit Reddiquette: https://support.reddithelp.com/hc/en-us/articles/205926439-Reddiquette
- Reddit Developer Terms: https://redditinc.com/policies/developer-terms
- Instagram Content Publishing API docs: https://developers.facebook.com/docs/instagram-platform/instagram-api-with-instagram-login/content-publishing/
- Meta Platform Terms: https://developers.facebook.com/terms/
