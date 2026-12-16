# The facts file

`scripts/build_board.py` reads one JSON file and does all the maths. You only collect facts.

```json
{
  "title": "Acme and 2 invoicing tools",
  "subtitle": "Invoicing for small agencies, Europe",
  "headline": "One sentence with the main finding, written last",
  "checked": "2026-12-16",
  "currency": "EUR",
  "team_size": 3,
  "rates": { "USD": 0.93 },
  "rates_note": "ECB reference rates of 15 December 2026",
  "maker": "Made by Acme, from public pages only.",
  "jobs": ["Creates invoices", "Chases late payers", "Gets you paid"],
  "features": [{ "key": "reminders", "label": "Automatic reminders" }],
  "us": {
    "name": "Acme", "source": "https://acme.example/pricing", "checked": "2026-12-16",
    "plans": [{ "name": "Pro", "price": 30, "jobs": ["yes", "yes", "no"], "note": "billed yearly" }],
    "features": { "reminders": { "mark": "yes", "plan": "Pro" } }
  },
  "rivals": [{
    "name": "Billo", "source": "https://billo.example/pricing", "checked": "2026-12-16",
    "same_buyer": "yes",
    "why": "One sentence: why you meet them, or why not.",
    "plans": [{ "name": "Team", "price": 12, "currency": "USD", "per": "user", "max_users": 10, "jobs": ["yes", "partial", "unknown"], "note": "billed yearly" }],
    "features": { "reminders": { "mark": "yes", "plan": "Team", "words": "Their own words, 15 at most" } },
    "alive": [
      { "signal": "Pricing page read in full", "url": "https://billo.example/pricing", "date": "2026-12-16" },
      { "signal": "Release note from November", "url": "https://billo.example/changelog", "date": "2026-11-20" }
    ],
    "say": "What the buyer says", "show": "What you show them"
  }],
  "win": ["Three facts"], "lose": ["Three facts"],
  "moves": [{ "do": "What to do", "why": "The fact behind it" }]
}
```

## Field rules

- `jobs`: 3 to 5 steps of the buyer's job, in the order they happen. Every plan gets one mark per job.
- Marks: `yes`, `partial`, `no`, `unknown`. Use `no` only when the page says so or a plan table leaves it out. Anything else is `unknown`.
- `price`: per month, as published. `0` is a free plan. `null` means no public price: the plan stays in the tables, never on the map.
- `per`: `company` (default) or `user`. User prices are multiplied by `team_size`.
- `max_users`: only when the plan has a limit. A plan with too few seats is left out of the price comparison.
- `plan` on a feature: the cheapest plan that has it. Leave it out when it is an add-on or the plan has no name.
- `rates`: what one unit of a foreign currency is worth in yours.

## How the numbers are made

- **Height on the map:** yes counts 1, partly counts ½, everything else 0.
- **Price check:** each of your plans against every rival plan that does at least as much. Two or more cheaper rivals: "At risk". One cheaper, or a cheaper one within half a job: "Needs proof". None: "Holds". No rival shows a usable price: "No prices".
- **Closeness:** half from `same_buyer`, half from how many of your jobs they also do.
- **We have / they have:** only where one side is `yes` and the other is `no`. Unknown never counts as a win.
- **Where it belongs:** your cheapest plan that costs at least as much as the cheapest rival plan with that feature.
