---
name: signal-finder
description: Find which target companies have a fresh reason to buy right now (hiring, funding, new leader, expansion, tender, regulation deadline, competitor trouble) and give a ranked list with the dated source, who to contact by role and an opening line. Use on "who should I reach out to this week", "find buying signals", "warm accounts", "kogo dziś zaczepić".
---

# Signal finder

Cold outreach works when there is a reason. You find the reason, with proof and a date.

## What you need

1. **What you sell** (website or 2 lines) and the problem it solves.
2. **Where to look:** a list of target companies (up to 25), or a segment ("logistics firms in Germany, 200–2,000 people").
3. Optional: signals that matter most for this offer.

## Signals (last 90 days only)

| Signal | Why it matters | Where to find it |
|---|---|---|
| Hiring for roles your product helps or replaces | budget and pain exist now | their careers page, job boards |
| New leader in the buying function (first 100 days) | new leaders change vendors | press release, news |
| Funding, acquisition, new market or office | money and new needs | press, news |
| Public tender or market consultation | they are buying | official tender portals |
| Regulation with a deadline that hits them | forced timing | official/regulator pages |
| Tech change (new platform, migration) | integration and change work | job ads, case studies, press |
| Complaints about a current vendor or outages | switching moment | public reviews, news |
| Event, award, report they published | easy, warm opener | their site, LinkedIn page |

## Steps

1. Restate the offer as "we help <who> <do what>". Pick the 4–5 signals that best fit it.
2. For each company (or for companies found in the segment), search public sources for those signals. Keep only items with a **date** and a **link**. Search each company separately. Best sources first: stock-exchange reports for listed companies, trade press, the company's own news and careers pages; general news search is noisy (blogs, review sites). If a page shows no date, mark the date "inferred" or leave the signal out.
3. Score each company: strong (fresh, directly tied to the offer) / medium / weak. Drop weak ones unless the user asked for all.
4. For each strong or medium company write: who to contact **by role** (e.g. Head of Operations), why now, one opening line that mentions the signal without being creepy.

## Output

Line 1: "N of M companies have a fresh reason to talk. Start with these 5."

| Rank | Company | Signal (date) | Source | Why it matters for us | Contact role | Opening line |
|---|---|---|---|---|---|---|

Then: 3 companies to drop for now and why, and a suggestion to rerun in 2 weeks.

## Rules

- Public sources only. Every signal has a link and a date; older than 90 days is labelled "old".
- Roles, not private personal data. Do not scrape or guess personal emails or phone numbers.
- Opening lines refer to public business news, never to someone's personal life.
- If nothing fresh is found for a company, say "no signal found" rather than stretching a weak one.

## Example prompt

> We sell a tool that helps account managers keep big clients. Which of these 15 agencies have a reason to talk now? <list>
