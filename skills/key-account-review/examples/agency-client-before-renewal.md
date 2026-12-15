# Example: health check and risk radar before a renewal

> Test run on 15 Dec 2026 with **sample** account notes (made-up client of a digital agency), using the health score and risk radar from `references/`.

## Input

> Health check on our biggest client before the renewal in March. Notes below.
>
> - Client: Helix Energy, retainer €18k/month, 2 years. Renewal 31 Mar 2027.
> - Oct QBR: they liked the new customer portal; NPS from their team 8/10. Portal logins up 40% since launch (our dashboard).
> - Nov: our sponsor (Head of Digital, Kasia) left the company. New CDO started 1 Dec, we haven't met.
> - Tickets: 3 escalations in Nov about slow fixes; 1 still open (payment page bug, 34 days).
> - Day-to-day contact (product owner, Tomasz) is still friendly, asked us about an app for field engineers.
> - Invoices paid on time. Their procurement asked in Dec for "all vendor contracts for review".

## Output

```
Helix Energy · Score 9/20 (At risk) · Risk: High · Renewal in 106 days · Value €18k/month
```

**Health score**

| # | Question | Score | Why |
|---|---|---|---|
| 1 | Sponsor contact in last 6 weeks | 0 | Kasia left in Nov; CDO not met |
| 2 | Three+ active contacts | 1 | only Tomasz is active (unsure: 1) |
| 3 | Know who signs the renewal | 0 | probably the new CDO, unconfirmed |
| 4 | Client can name a recent result | 2 | portal praised at the Oct QBR, logins +40% |
| 5 | Delivery on time and scope | 0 | 3 escalations in Nov |
| 6 | Replies within 2 working days | 1 | not stated (unsure: 1) |
| 7 | Met our last promise | 0 | payment bug open 34 days |
| 8 | Written 90-day plan | 1 | not stated (unsure: 1) |
| 9 | Open to new ideas | 2 | Tomasz asked about a field-engineer app |
| 10 | Renewal > 90 days or on track | 2 | 106 days away |

Lowest: sponsor contact, who signs, delivery, last promise.

**Risk radar**

| Signal | Score | Seen |
|---|---|---|
| Main contact left | 3 | Kasia left in Nov |
| New senior person, not introduced | 2 | CDO since 1 Dec, not met |
| Contract review | 2 | procurement wants "all vendor contracts" |
| Complaints / escalations | 2 | 3 in Nov, 1 open 34 days |
| Only one contact | 2 | Tomasz |
| **Total** | **11 → High** | |

**What it might mean (guesses):** the new CDO may be reviewing vendors before setting a budget; the open bug could be the first thing they hear about us.

**Next 48 hours**
1. Fix the payment-page bug and send a short written note on what changed in our process (needs no reply from the client).
2. Ask Tomasz for a 15-minute intro to the CDO this week; prepare a one-page results summary (logins +40%, NPS 8, roadmap).
3. Tell our founder/head of accounts today: risk is High.

**Ask the client:** "What does the vendor review look at, and when does it end?"

**30-day plan**
| Action | Owner | By |
|---|---|---|
| Close the payment-page bug + process note | delivery lead | 18 Dec |
| Intro to the CDO via Tomasz | account manager | 19 Dec |
| One-page results summary for the CDO | account manager | 8 Jan |
| Confirm who signs the renewal | account manager | 15 Jan |
| Scope the field-engineer app with Tomasz (hold until risk is Medium) | account manager + architect | after the CDO meeting |

**Renewal runway (from today, day −106):** results review with the CDO by day −90 · proposal by −60 · paperwork at −30. Hold any expansion or rate change until the CDO meeting has happened.

## What changed vs the first version of this skill

The first version used six home-made areas and called this account "Amber". The playbook's scoring rules (a strong commercial signal raises the level; unknowns are not zero) made it **High**, which fits a sponsor change plus a vendor review 3.5 months before renewal.
