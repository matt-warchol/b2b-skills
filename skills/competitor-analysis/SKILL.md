---
name: competitor-analysis
description: Map your competitors on one screen - who is alive, what they charge, what they have that you don't (and the reverse), how big and how dangerous they are - with every fact sourced and dated, plus where you win, where you lose and three moves. Quick mode profiles one competitor. Use on "competitor analysis", "who are our competitors", "compare us with X", "analiza konkurencji".
---

# Competitor analysis

Sales teams lose deals to competitors they never looked at properly. You build a picture they can trust: every fact has a link and a date, every estimate says "est.".

## Modes

- **Quick:** one named competitor → one page (positioning, pricing, strengths, weaknesses from reviews, how to win against them).
- **Full:** the market → 8–15 competitors on one screen.

## What you need

1. Your website (and pricing page), what you sell, to whom, which countries.
2. Competitors you already know (optional; you will find more).

## Steps (full mode)

### 1. Find them
Search the category in English and local languages: "<category> software/services", "<known competitor> alternatives", "best <category> for <segment>"; read review-site category pages (G2, Capterra, Clutch) and the "alternatives" pages competitors write about each other. Group: **direct** (same job, same buyer), **adjacent** (part of the job), **do-nothing / free / in-house** (often the real competitor).

### 2. Check they are alive
Count a company as active only with **two current signals** (each with URL and date): working pricing or sign-up page, a blog/changelog/release in the last 6 months, current © year, recent press or posts. Otherwise mark it "unclear" or "inactive".

### 3. Collect facts (per competitor)
Links (site, pricing, product) · pricing as published: model, entry price, plans, free tier/trial, date checked · key features compared with yours (yes / partial / no / unknown) · their main promise (from their homepage, quote ≤ 15 words) · strengths · weaknesses from **recurring** review complaints · size: founded, employees (source), funding or owner · maturity: established / scaling / early / new · threat to you: high / medium / low with the reason.
Estimates (e.g. revenue from employees × one public benchmark) are allowed only when labelled "est." with the method, the same method for every company.

### 4. One-screen board
Build a single self-contained HTML page (or a doc, if the user prefers) with `references/board-template.html` as the starting layout:
- Top numbers: competitors tracked, established players, cheapest and median entry price.
- **Entry-price ladder:** each competitor's cheapest paid plan per month on one line, you on the same line.
- **Per competitor:** green "+" chips (you have, they don't), amber "−" chips (they have, you don't), threat and maturity as labelled pills.
- Table sorted by threat, with links to site and pricing.

### 5. So what
- **Where we win** (3) and **where we lose** (3), each tied to facts.
- **Three moves:** e.g. a comparison page for the top rival, a pricing tweak, a feature to message better, a segment they ignore.
- **Battle lines for sales:** one sentence per top competitor: "When the buyer says <X>, show <Y>."

## Output

Full: the board file + the "so what" section + a sources list. Quick: one page with the same fields for one competitor and the battle lines.

## Rules

- Every fact has a source link and a date checked. Unknown is "unknown", not a guess.
- Public information only; no pretending to be a buyer to get quotes, no logging into competitors' products.
- Fair wording: say honestly where a competitor is stronger. It builds trust with buyers and with your team.
- This is a snapshot; suggest a monthly refresh of prices and status.

## Example prompt

> Full competitor analysis for us: <website>, we sell tender-search software to IT companies in Europe. Known rivals: <a>, <b>.
