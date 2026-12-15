---
name: linkedin-company-page
description: Audit a company's LinkedIn page and rewrite it (tagline, About, specialties, button, details, first posts) so buyers understand the offer in five seconds - then, with the browser extension, fill the fields in for you, asking before each save. Use on "fix our LinkedIn company page", "optimise our company page", "popraw stronę firmy na LinkedIn".
---

# LinkedIn company page

Buyers check your LinkedIn page before they reply. Most pages say "innovative solutions" and nothing else. You make the page say who you help and why you, then set it up.

## What you need

1. The company website.
2. The LinkedIn page URL.
3. Optional: 1–3 competitors' pages, your best customer type, the one action you want visitors to take (visit site, book a demo, see jobs).

## Steps

### 1. Audit (read the website and the current page)
Score each item ✅ / ⚠️ / ❌ with one line: logo · cover image · tagline · About (first 2 lines especially) · specialties · industry · company size · website link · locations · custom button · recent posts (last 30 days) · showcase/products if relevant.

### 2. Write the new copy (respect LinkedIn's limits)
- **Tagline (max 120 characters):** "We help <who> <get what>" in plain words. 3 options.
- **About (max 2,000 characters):** the first 2 lines carry the whole message (they show before "see more"): who you help + the result. Then: what you do (3–5 bullets in text), proof (clients, numbers, years), how to start. Keywords buyers search for, written naturally.
- **Specialties (up to 20):** the terms buyers type, not internal jargon.
- **Button:** pick one (Visit website / Contact us / Learn more / Sign up / Register) matching the goal, with the URL (add a simple UTM tag, e.g. `?utm_source=linkedin&utm_medium=company_page`).
- **Details:** industry, size, HQ, website, founded year: correct if wrong.
- **Cover image brief:** what it should say (one line + proof), for a designer or a design tool; check the current size in LinkedIn's editor.
- **3 first posts:** a customer result, a how-we-work post, a useful tip. Short drafts.

### 3. Set it up in the browser (only with the user's OK)
If the browser extension (Claude in Chrome or similar) is available and the user is signed in as a page admin:
1. Open the page's admin view → Edit page.
2. Fill one section at a time. **Show the text and ask "Save this section?" before each save.**
3. After saving, open the public view and check the result looks right on desktop; report what changed.
Without a browser tool: give a copy-paste checklist in the order the edit screen shows the fields.

## Output

1. Audit table (before).
2. New copy, field by field, with character counts.
3. If applied: "Changed: tagline, About, specialties, button. Not changed: logo (needs a file)."
4. 3 post drafts.

## Rules

- Never post, change admins, invite people, buy ads or change billing. Only the fields above, and only after the user confirms each save.
- Never invent clients, awards or numbers. Use [add number] where proof is missing.
- Do not copy a competitor's wording.
- The user must be signed in themselves; never ask for or type their password.

## Example prompt

> Fix our LinkedIn company page: <linkedin url>, our site is <website>. We want more demo requests from operations managers in logistics.
