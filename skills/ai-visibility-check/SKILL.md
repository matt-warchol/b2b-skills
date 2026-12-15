---
name: ai-visibility-check
description: Check whether ChatGPT, Perplexity, Gemini and other AI assistants can find, understand and recommend your company when buyers ask, and get the five fixes that matter most, in plain words. Use on "does ChatGPT recommend us", "AI search visibility", "GEO check", "czy AI poleca naszą firmę".
---

# AI visibility check

More buyers ask an AI assistant "best <category> for <need>" before they search. You check if the company shows up, what the AI says, and what to fix.

## What you need

1. Company website.
2. What you sell, to whom, in which countries, and 2–3 main competitors.
3. Optional: answers you got by asking ChatGPT/Perplexity yourself (paste them; they are the best evidence).

## Steps

### 1. Buyer questions (10)
Write 10 questions a real buyer would ask an AI, from broad to specific: "best <category> for <segment>", "<competitor> alternatives", "how to <job> for <segment>", "<category> in <country>", "is <your brand> good". Use the buyer's language.

### 2. Who gets mentioned
Use web search as a stand-in for what AI assistants read, and any answers the user pasted. For each question note: are you mentioned, which competitors are, which sources come up (directories, review sites, Reddit, lists, Wikipedia, news). Be clear this is an estimate: AI answers change by user, time and model.

### 3. Can AI read and trust your site
Check the site directly:
- `robots.txt` does not block AI crawlers you want (GPTBot, OAI-SearchBot, PerplexityBot, ClaudeBot, Google-Extended) unless that is a choice.
- The homepage says plainly what you do, for whom, where, and the price model; key pages are in the HTML (not only loaded by scripts).
- Facts AI needs are on the site: pricing, locations, clients/case studies, comparisons, FAQ.
- Organization schema markup, consistent name/address, an About page with real people.
- Optional `llms.txt` (nice to have, not essential).

### 4. Off-site trust
Directory and review profiles (complete? same description?), mentions in lists/articles, community discussions. AI repeats what many trusted sources agree on.

## Output

1. **Score:** Visible / Partly visible / Invisible, with one line why.
2. Table: Question · You mentioned? · Who is mentioned · Sources AI is likely using.
3. Site checks: ✅ / ⚠️ / ❌ with the fix.
4. **Top 5 fixes**, in plain words, ordered by impact and effort (e.g. "Add a pricing page that states the model and starting price", "Get listed and reviewed on the 2 directories that come up in every answer").
5. The 10 questions to re-ask monthly, so the user can track change.

## Rules

- No promises of rankings or mentions; say what improves the odds.
- Separate what you saw (with links) from what you estimate.
- Do not recommend fake reviews, hidden text or mass-posting in communities.

## Example prompt

> Does ChatGPT recommend us? We're <company> (<url>), we do payroll outsourcing for mid-size firms in Spain. Competitors: <a>, <b>.
