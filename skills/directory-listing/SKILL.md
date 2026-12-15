---
name: directory-listing
description: Get your company or product listed on B2B directories and review sites (Clutch, G2, Capterra, GoodFirms, industry and local directories) - pick the ones worth it, prepare one listing pack with pricing, then submit each in the browser with your OK and keep a log. Use on "list us on directories", "get us on Clutch and G2", "dodaj firmę do katalogów".
---

# Directory listing

Buyers and AI assistants both look at directories and review sites. A complete, consistent listing on the right 10 sites beats a half-filled one on 50.

## What you need

1. Website and, if it is a product, the pricing page.
2. What you sell, to whom, where (countries).
3. Logo (square) and 2–4 screenshots or photos.
4. Optional: directories you are already on.

## Steps

### 1. Pick the directories (table, before submitting anything)
Start from `references/directories.csv`: 137 directories and profile sites with fit, link type (dofollow/nofollow), whether a badge is required to stay listed, cost and priority, from real submission batches (checked Nov 2026; sites change, so recheck each before submitting). Filter by `fit` (all / SaaS / AI / agencies …) and start with `business profile` and `start here` rows.
For a service firm: Clutch, GoodFirms, DesignRush, Sortlist, Google Business Profile, local chambers/industry associations. For software: G2, Capterra/GetApp/Software Advice, TrustRadius, SaaSworthy, Product Hunt (launch day only), AlternativeTo, category-specific lists. Add 2–3 for the country and industry.
For each, check up front and write in the table: free or paid · needs a badge or backlink to your site to stay free · link type (follow/nofollow) if visible · needs reviews to show · effort. **Skip** sites whose free plan requires a badge or only gives a nofollow link, unless the audience there is valuable; say why.

### 2. Build one listing pack (reuse everywhere, consistent)
Company/product name · one-liner (≤ 60 chars) · short description (≤ 160) · medium (≤ 500) · long (≤ 2,000) · categories and tags · **pricing: model (subscription/one-off/project/hourly), plans and prices, free plan or trial, pricing page URL** · founded year · team size · HQ address · languages · key clients or results you may name · logo and screenshots · contact email for the listing (a shared one, not personal) · social links.

### 3. Submit in the browser (only with the user's OK)
With a browser extension and the user signed in (or creating accounts themselves):
- One directory at a time. Fill fields from the pack. **Show the filled form and ask "Submit?" before each submit.**
- Upload logo/screenshots from the files the user gave.
- If a site asks you to upvote or support others first, do a few genuine actions only if the user allows, then continue.
- Email verification, captchas and passwords: the user does them.

### 4. Log
After each: status (live / pending review / needs action / skipped), URL, date, link type, next action.

## Output

1. Directory shortlist table with the up-front checks.
2. The listing pack (copy-paste ready).
3. Submission log (CSV): `directory,url,status,date,link_type,next_action`.
4. Next steps: which ones need reviews, and a short review-request email for 3 happy clients.

## Rules

- Always fill pricing (model, prices, URL) when the form allows it.
- Same name, address and description everywhere (consistency helps search and AI).
- Never pay, accept paid upgrades or agree to terms without the user's explicit yes.
- Never write fake reviews or ask for reviews in exchange for rewards where the site forbids it.

## Example prompt

> List our product on the B2B directories that matter. Site: <url>, pricing: <url>. Logo and screenshots attached.
