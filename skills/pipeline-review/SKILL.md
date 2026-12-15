---
name: pipeline-review
description: Read a CRM or spreadsheet export of open deals and tell the salesperson what to chase this week, which deals are at risk, what to close as lost, a realistic forecast and questions for the 1:1 with the manager. Use on "review my pipeline", "what should I focus on this week", "przejrzyj mój lejek".
---

# Pipeline review

A weekly 15-minute review beats a monthly panic. You do the boring checks so the user can spend the time on the right deals.

## What you need

- An export (CSV/Excel) or a pasted list of open deals. Useful columns: deal name, company, value, stage, close date, last activity date, next step, owner, created date. Work with what is there.
- Optional: this month's or quarter's target, the stage definitions your team uses.

## Steps

1. If a file is given, load it with code and compute: days since last activity, days in current stage, close date in the past, missing next step, deal age. Do the arithmetic in code, not in your head.
2. Flag issues:
   - **Stalled:** no activity in 14+ days (or 2× the usual for that stage).
   - **No next step** or next step without a date.
   - **Close date passed** or pushed more than twice (if history is available).
   - **Stage doesn't match evidence** (e.g. "negotiation" with no proposal sent).
3. Rank deals to chase: value × how close it is × how fresh it is. Pick the top 5.
4. Build a forecast view: **Commit** (verbal yes, paperwork in progress), **Best case** (proposal out, active), **Pipeline** (rest). Compare to target if given.

## Output

1. **This week, chase these 5:** deal · value · one specific action (not "follow up": "send the security answers Anna asked for and propose Tue/Wed for legal review").
2. **At risk:** table of stalled / no next step / past close date, with the fix.
3. **Close as lost or park:** deals with no life, one line each why. Cleaning the pipeline is a win, not a failure.
4. **Forecast:** Commit / Best case / Pipeline totals, gap to target, and one honest sentence.
5. **For your 1:1:** 3 questions or asks for the manager (help on a deal, an exec intro, a pricing exception).
6. If a file was given: a cleaned CSV with the new columns (days_idle, flag, suggested_action).

## Rules

- Totals and day counts come from code over the data; state the date you used as "today".
- Do not change stages or values in anyone's CRM; suggest, the user decides.
- Say when the data is too thin to judge (e.g. no activity dates).

## Example prompt

> Here's my HubSpot export of open deals. What should I focus on this week? Target this quarter is €400k. <file>
