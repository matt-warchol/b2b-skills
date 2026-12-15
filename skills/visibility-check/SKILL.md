---
name: visibility-check
description: Check whether buyers and AI assistants can find and understand your company - a 10-minute landing-page check (message in five seconds, one next step, proof, pricing, mobile, speed, search basics) plus whether ChatGPT, Perplexity and Gemini recommend you - with traffic lights, rewritten copy and the five fixes that matter most. Use on "check our website", "does ChatGPT recommend us", "why doesn't our page convert", "GEO check", "sprawdź naszą stronę", "czy AI poleca naszą firmę".
---

# Visibility check

Two questions in one pass: does the page convince a busy buyer, and do AI assistants know you exist? You give fixes a marketer can hand to whoever edits the site.

## What you need

1. The page URL (homepage or a landing page) and the one action you want (book a demo, sign up, contact).
2. What you sell, to whom, where, and 2–3 competitors.
3. Optional: answers you got by asking ChatGPT/Perplexity yourself (paste them; they're the best evidence for part B).

## A. The page (score ✅ / ⚠️ / ❌, quoting what you saw)

1. **5-second test:** from the top of the page only, can a stranger say what you do, for whom, and why you? Quote the headline.
2. **One clear next step** above the fold, repeated lower; not five competing buttons.
3. **Proof** near the top: logos, numbers, case studies, named people.
4. **Objections answered:** price or price model, how it works, how long it takes, security, FAQ.
5. **Mobile:** at phone width, readable, button reachable. **Speed:** PageSpeed Insights (pagespeed.web.dev) mobile score and top issue, if you can run it.
6. **Contact works** (don't submit forms) · **Search basics:** title and meta description, one H1, alt text, not blocked from indexing · **Legal basics:** HTTPS, privacy, cookie banner where required, company details in the footer.

## B. AI search

1. Write 10 questions a real buyer would ask an AI, broad to specific: "best <category> for <segment>", "<competitor> alternatives", "<category> in <country>", "is <brand> good".
2. For each: are you mentioned, which competitors are, which sources come up (directories, review sites, lists, Reddit, news). Use web search as a stand-in plus any pasted AI answers; say it's an estimate.
3. Can AI read you: `robots.txt` doesn't block the AI crawlers you want (GPTBot, OAI-SearchBot, PerplexityBot, ClaudeBot, Google-Extended); key facts are in the HTML (what, for whom, where, price model); Organization schema; consistent name and address; optional `llms.txt`.
4. Off-site trust: directory and review profiles, mentions in lists, comparison pages.

## Output

1. One line per part: "Page: clear message, button below the fold on mobile. AI: invisible: nothing off-site mentions you."
2. Traffic-light tables for A and B (check · status · what we saw · fix).
3. **Top 5 fixes** across both, ordered by impact, each with **ready text** (headline options, button text, title tag, meta description) or the exact action ("list on these 2 directories": see `directory-listing`).
4. The 10 AI questions to re-ask monthly.

## Rules

- Quote what's on the page; separate what you saw (linked) from what you estimate.
- No promises of rankings or AI mentions; say what improves the odds.
- Truthful rewrites: no invented numbers or clients, [add number] instead.
- No fake reviews, hidden text or mass-posting.

## Example prompt

> Check our landing page <url> for HR directors (we want demo bookings) and whether ChatGPT recommends us. Competitors: <a>, <b>.
