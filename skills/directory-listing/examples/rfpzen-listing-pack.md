# Example: RFPzen listing pack and shortlist

> Test run on 15 Dec 2026 for a real product (rfpzen.com). The pack uses the live pricing (`/pricing`, updated 12 Dec 2026). The browser submission step was run for RFPzen in earlier batches with Claude in Chrome; this example shows the prep the skill does before submitting. Directory gates marked "check" must be confirmed on the site before submitting.

## Input

> List RFPzen on the B2B directories that matter. Site: rfpzen.com, pricing: rfpzen.com/pricing. Logo and 3 screenshots attached.

## Output

### 1. Shortlist (checked before submitting)
| Directory | Why | Free? | Gate to stay free | Link | Effort | Decision |
|---|---|---|---|---|---|---|
| G2 | buyers and AI assistants read it | yes (free profile) | none | profile link | medium | **Submit** |
| Capterra / GetApp / Software Advice | one form, three sites | yes (free listing) | none; paid for clicks | check | medium | **Submit** |
| SaaSworthy | software category pages rank well | yes | check | check | low | **Submit** |
| AlternativeTo | "alternatives to …" searches | yes | none | check | low | **Submit** |
| Product Hunt | launch-day traffic only | yes | none | follow | high (launch prep) | **Later**: plan a launch day |
| Crunchbase | company facts AI reuses | yes | none | – | low | **Submit** |
| Huzzler, Super Launch | small launch directories | yes | badge on your site or nofollow link only on the free plan (seen in an earlier batch) | nofollow | low | **Skip** |
| EU/Poland public-procurement and IT associations | niche audience: bid teams | varies | check | check | medium | **Ask the user** which ones they belong to |

### 2. Listing pack (same text everywhere)
- **Name:** RFPzen
- **One-liner (≤60):** Public tenders that fit your company, with a plan to win
- **Short (≤160):** RFPzen finds public tenders, RFPs and RFQs that fit your company from 73 countries and shows how to win them. Free to search; paid plans find, plan and help you bid.
- **Medium (≤500):** Every month RFPzen reads about 16,000 new public notices from 73 countries and picks the 40–90 that fit your company. Each match has a fit score, a plan to win (steps, who to email, what to ask) and a pipeline from "interesting" to "won". Hidden gems show tenders where fewer companies bid. Built for sales teams at IT and software companies that want a steady flow of bids without a full-time bid team.
- **Categories:** RFP software · Proposal management · Public procurement / tender search · Lead generation · Sales intelligence
- **Pricing (always filled):**
  - Model: subscription, per company, EUR excl. VAT, unlimited users; yearly = 20% off
  - Free: €0 (search all tenders + 10 matched tenders)
  - Pro: €199/month (€159/month yearly)
  - Team: €499/month (€399/month yearly)
  - Founding Partner: €999/month, 3-month programme (€2,997 total)
  - Free plan: yes; card needed: no
  - Pricing page: https://rfpzen.com/pricing
- **Contact for listings:** hi@rfpzen.com
- **Media:** logo (square), 3 screenshots (matches list, win plan, pipeline)
- **Missing, ask the user:** founded year, team size, HQ address as it should appear publicly.

### 3. Submission log (after the browser step)
```
directory,url,status,date,link_type,next_action
G2,,to submit,,,
Capterra,,to submit,,,
SaaSworthy,,to submit,,,
AlternativeTo,,to submit,,,
Crunchbase,,to submit,,,
Huzzler,,skipped,2026-12-15,nofollow,badge required on free plan
```

### 4. Next steps
G2 and Capterra profiles show up better with reviews. Review request for 3 happy users:
> "Hi **[name]**, you've been using RFPzen for [x] weeks. Would you leave a short, honest review on **G2**? 5 minutes, here's the link: [link]. Thank you!"
