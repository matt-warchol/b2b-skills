# Example: weekly pipeline review

> Test run on 15 Dec 2026 on a **sample** CRM export (`sample-pipeline.csv`, 10 made-up deals). Day counts and totals were computed with code; the cleaned file is `sample-pipeline-reviewed.csv`.

## Input

> Here's my CRM export of open deals. What should I focus on this week? Target this quarter is €400k.

## Output

"Today" used: **15 Dec 2026**. 10 open deals, **€689k** total.

### 1. This week, chase these 5
| Deal | Value | Action |
|---|---|---|
| Nordwind Logistik – Portal rebuild | €120k | Run the legal review call on **17 Dec**; ask what else must happen to sign by the 20th, and who signs. |
| Corvo Finance – Analytics dashboard | €52k | Close date is **today**. Hold the CFO pricing call on 18 Dec and agree a new close date in writing. |
| Atlas Retail – Support retainer | €36k | Verbal yes: send the contract on **16 Dec** with a 15-minute signing call proposed. |
| Helix Energy – Data platform phase 2 | €85k | In "negotiation" but silent for 27 days and no next step. Call the sponsor; offer two dates for a decision meeting. |
| Orrin Manufacturing – Integration | €95k | Quiet for 20 days; confirm the IT workshop on 19 Dec is still on, send the agenda today. |

### 2. At risk
| Deal | Problem | Fix |
|---|---|---|
| Helix Energy | stalled 27 days, no next step | as above |
| Kestrel Outdoor (€150k) | stalled 48 days, close date 30 Nov passed, next step without date | One honest email: "Is this still a priority for Q1?" Move close date or park. |
| Orrin Manufacturing | stalled 20 days | as above |

### 3. Close as lost or park
- **Tamsin Foods (€18k):** proposal sent, 74 days silent, close date passed, no next step: close as lost, ask why.
- **Larch Hotels (€28k):** discovery, 76 days silent: park in nurture.

### 4. Forecast
| Bucket | Deals | Value |
|---|---|---|
| Commit | 1 | €36k |
| Best case | 2 | €172k |
| Pipeline | 4 | €228k |
| Pipeline (at risk) | 3 | €253k |

Commit + best case = **€208k against a €400k target: a gap of €192k**. Only Nordwind, Corvo and Atlas can realistically close in the 16 days left; Helix would have to move this week.

### 5. For your 1:1
1. Can we get an exec sponsor call with Helix Energy this week?
2. Is there room on Corvo's price if the CFO pushes, and what do we ask for in return?
3. OK to close Tamsin and park Larch, so the forecast reflects reality?

### 6. Cleaned file
`sample-pipeline-reviewed.csv`: added `days_idle`, `age_days`, `flag`, `forecast`, `chase_score`.
