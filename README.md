<p align="center">
  <img src="assets/readme/hero.svg" alt="B2B skills, for people who sell, not code. 12 AI skills for sales, marketing and account management." width="100%">
</p>

<h1 align="center">B2B skills</h1>

<p align="center"><b>12 AI skills for people who sell, market and keep clients.<br>They do the work, not just the writing. No code.</b></p>

<p align="center">
  <a href="#see-it-work">See it work</a> ·
  <a href="#install-in-2-minutes">Install</a> ·
  <a href="#the-12-skills">The 12 skills</a> ·
  <a href="#chains">Chains</a> ·
  <a href="#faq">FAQ</a> ·
  <a href="https://avo42.com/b2b-skills">Website</a>
</p>

<p align="center">
  <img alt="Skills" src="https://img.shields.io/badge/skills-12-141413?style=flat-square">
  <img alt="Agent Skills compatible" src="https://img.shields.io/badge/Agent%20Skills-compatible-2F855A?style=flat-square">
  <img alt="Claude Code plugin" src="https://img.shields.io/badge/Claude%20Code-plugin-141413?style=flat-square">
  <img alt="License MIT" src="https://img.shields.io/badge/license-MIT-8A8882?style=flat-square">
  <img alt="Tested on real cases" src="https://img.shields.io/badge/tested-real%20cases-E2D4B8?style=flat-square&labelColor=141413">
</p>

---

## See it work

<p align="center"><img src="assets/demos/hero-tender-to-bid.gif" alt="Demo: tender-finder finds 39 open tenders, tender-go-no-go decides GO WITH A PARTNER, proposal-creator makes a 2-page offer in the seller's brand" width="800"></p>

<p align="center"><sub>From tender to bid: find 39 open tenders → decide on the best one → a 2-page offer in your own brand. Real TED data, real test runs.</sub></p>

**Why not just ask Claude?** You can, and for one-off emails you should. These skills are for work a plain prompt gets wrong or can't do:
- **They reach things a chat can't:** TED's tender API, the official notice XML, your calendar and meeting transcripts, your Excel files, your browser.
- **They carry real know-how:** an account-management playbook from an agency grown to 110 people, 137 checked directories, 45 tested CPV codes, a 2-page offer format that wins.
- **They produce finished files:** a branded PDF offer, a filled security questionnaire, a case study one-pager, a CRM note.
- **They follow rules a prompt forgets:** sources and dates for every fact, nothing sent or saved without your OK.

## Install in 2 minutes

**Claude (web, desktop, mobile)**: no code.
1. Download a ZIP from [`dist/`](dist/), e.g. [`proposal-creator.zip`](dist/proposal-creator.zip).
2. In Claude: **Customize → Skills → + → Create skill → Upload a skill**, pick the ZIP. (Skills need code execution on; on Team/Enterprise an owner may need to enable skills.)
3. Ask in plain words: *"Write a proposal for Kestrel after today's call."* Claude picks the skill.

**Claude Code**
```
/plugin marketplace add matt-warchol/b2b-skills
/plugin install b2b-skills@b2b-skills
```
**Any agent with Agent Skills** (Codex, Cursor and others): `npx skills@latest add matt-warchol/b2b-skills`

Connect your apps in Claude (calendar, email, meeting notes, CRM) and the skills that use them pull the data themselves. 🌐 skills need the Claude in Chrome extension to click for you; without it you get copy-paste text.

## The 12 skills

### Win public tenders
Find tenders that fit, decide fast, ask the buyer the right questions.
<details>
<summary><b><code>tender-finder</code></b>: The 10 open public tenders that fit your company, linked to the official notices.</summary>
<br>
<img src="assets/demos/tender-finder.gif" alt="Demo of Tender finder" width="720">

| | |
|---|---|
| **Plain prompt** | Web search mostly finds old or closed tenders, and TED's pages come back empty to AI. |
| **With the skill** | A tested route through TED's free search API, 45 checked CPV codes and phrases in 6 languages. |
| **When** | Weekly, or when you want new pipeline from the public sector. |
| **Try** | `Find public tenders for our company: we build custom web and mobile apps for public-sector clients, 60 people, Poland. Look in Poland and at the EU institutions.` |
| **Related** | [Free tender tools](https://rfpzen.com/free-tools) by RFPzen. CPV code finder and search builder. For new matching tenders every day, there is RFPzen. |

[SKILL.md](skills/tender-finder/SKILL.md) · [Full example: A Polish software house, best 10 of 39 open notices](skills/tender-finder/examples/software-house-poland.md) · [Page](https://avo42.com/b2b-skills/tender-finder/) · [ZIP](dist/tender-finder.zip)
</details>
<details>
<summary><b><code>tender-go-no-go</code></b>: Read one tender and decide in minutes: GO, GO WITH A PARTNER or NO-GO, plus the questions for the buyer.</summary>
<br>
<img src="assets/demos/tender-go-no-go.gif" alt="Demo of Tender go / no-go" width="720">

| | |
|---|---|
| **Plain prompt** | A summary of the notice page, which often loads empty, and a pep talk. |
| **With the skill** | Reads the official notice XML: award weights, knock-out conditions, deadlines. Scores 8 factors and writes the buyer questions in the buyer's language. |
| **When** | Before anyone spends days writing a bid. |
| **Try** | `Should we bid on this? <link>. We're a 60-person software house, two e-services references, ISO 27001, no geodesy work.` |
| **Related** | [Free tender audit](https://rfpzen.com/audit) by RFPzen. See which open tenders fit your company before you score them one by one. |

[SKILL.md](skills/tender-go-no-go/SKILL.md) · [Full example: A county e-services tender, scored 10 out of 16](skills/tender-go-no-go/examples/powiat-tarnogorski-e-services.md) · [Page](https://avo42.com/b2b-skills/tender-go-no-go/) · [ZIP](dist/tender-go-no-go.zip)
</details>

### Close deals
From your calendar to a branded offer, without copy-paste.
<details>
<summary><b><code>meeting-prep</code></b>: One screen before a call: the outcome to aim for, news, priorities, questions, open promises.</summary>
<br>
<img src="assets/demos/meeting-prep.gif" alt="Demo of Meeting prep" width="720">

| | |
|---|---|
| **Plain prompt** | You type who, when and why; you get a generic company summary. |
| **With the skill** | Finds the meeting in your calendar, reads past emails and notes, lists open promises, and states the one outcome the meeting must produce. |
| **When** | Ten minutes before any important call. · uses: Calendar, Email, Meeting notes, CRM |
| **Try** | `Prep me for my next meeting with <company> (it's in my calendar). We sell <what>.` |
| **Related** | [Free meeting agenda generator](https://armiqo.com/free-tools/client-meeting-agenda-generator/) by Armiqo. Turn the brief into an agenda with owners and dates. |

[SKILL.md](skills/meeting-prep/SKILL.md) · [Full example: A first call with a listed software house](skills/meeting-prep/examples/first-call-software-house.md) · [Page](https://avo42.com/b2b-skills/meeting-prep/) · [ZIP](dist/meeting-prep.zip)
</details>
<details>
<summary><b><code>call-follow-up</code></b>: Your call transcript becomes the follow-up email draft, a CRM note and the open questions. Also after trade fairs.</summary>
<br>
<img src="assets/demos/call-follow-up.gif" alt="Demo of Call follow-up" width="720">

| | |
|---|---|
| **Plain prompt** | You copy notes into a chat and get a polite email to paste somewhere. |
| **With the skill** | Pulls the transcript from your notes app, quotes the client's own words, drafts the email in the thread, flags what you still don't know. |
| **When** | Right after every sales or client call, or the day after a fair. · uses: Meeting notes, Calendar, Email, CRM |
| **Try** | `Write the follow-up for today's call with <company> (it's in my notes app) and the CRM note.` |
| **Related** | [Free follow-up email generator](https://armiqo.com/free-tools/client-follow-up-email-generator/) by Armiqo. For the client who went quiet after your first email. |

[SKILL.md](skills/call-follow-up/SKILL.md) · [Full example: A discovery call turned into an email and a CRM note](skills/call-follow-up/examples/discovery-call.md) · [Page](https://avo42.com/b2b-skills/call-follow-up/) · [ZIP](dist/call-follow-up.zip)
</details>
<details>
<summary><b><code>proposal-creator</code></b>: Call notes become a 2-page proposal in your own brand, with three priced options, as a PDF.</summary>
<br>
<img src="assets/demos/proposal-creator.gif" alt="Demo of Proposal creator" width="720">

| | |
|---|---|
| **Plain prompt** | A text offer in the chat that you then have to design. |
| **With the skill** | A 2-page PDF in your colours, fonts and logo (read from your website), 4 looks, 3 options, checked to fit exactly 2 pages. Plus the send email and call prep. |
| **When** | Within 48 hours of a good sales call. · uses: Meeting notes |
| **Try** | `Write a proposal for <client> after today's call (notes below). Our site: <your website>. Prices: <price list or 'propose'>. Look: founder, clean, dark or corporate. Sender: <name>.` |
| **Related** | [Free proposal generator](https://armiqo.com/free-tools/client-proposal-generator/) by Armiqo. A shorter route for a client you already have: pilot, expansion or renewal. |

[SKILL.md](skills/proposal-creator/SKILL.md) · [Full example: A pilot offer in Armiqo’s brand](skills/proposal-creator/examples/armiqo-pilot.md) · [Page](https://avo42.com/b2b-skills/proposal-creator/) · [ZIP](dist/proposal-creator.zip)
</details>

### Keep and grow clients
An account director's playbook, and the paperwork big clients send.
<details>
<summary><b><code>key-account-review</code></b>: Health score, risk radar, renewal runway and QBR, from an account director's playbook.</summary>
<br>
<img src="assets/demos/key-account-review.gif" alt="Demo of Key account review" width="720">

| | |
|---|---|
| **Plain prompt** | General advice: "stay close to your client, schedule a QBR". |
| **With the skill** | Matt Warcholinski's playbook from growing an agency to 110 people (Armiqo Brain): 10-question score, risk signals with first-48-hour moves, a dated runway. |
| **When** | Monthly for key clients, 120 days before a renewal, two weeks before a QBR. · uses: Email, Calendar, Meeting notes, CRM |
| **Try** | `Health check on our biggest client before the renewal in March. Here are the last meeting notes and the email thread with their new ops director.` |
| **Related** | [Free health score builder](https://armiqo.com/free-tools/customer-health-score-builder/) by Armiqo. Set your own weights and see every key account as green, amber or red. |

[SKILL.md](skills/key-account-review/SKILL.md) · [Full example: A client whose sponsor left before the renewal](skills/key-account-review/examples/agency-client-before-renewal.md) · [Page](https://avo42.com/b2b-skills/key-account-review/) · [ZIP](dist/key-account-review.zip)
</details>
<details>
<summary><b><code>security-questionnaire</code></b>: Fill a client's security questionnaire in the same Excel, every answer sourced, unknowns routed to owners.</summary>
<br>
<img src="assets/demos/security-questionnaire.gif" alt="Demo of Security questionnaire" width="720">

| | |
|---|---|
| **Plain prompt** | Answers in a chat that you copy cell by cell, and a risky "yes" where you have no proof. |
| **With the skill** | Writes into the same file with a source per answer, flags old evidence, routes open questions to IT, legal or HR, and refuses claims you can't back. |
| **When** | When procurement sends the spreadsheet. |
| **Try** | `Fill in this vendor security questionnaire. Use our last questionnaires and our security policy (attached). Anything unclear goes to our CTO.` |
| **Related** | [Autofill for Chrome](https://rfpzen.com/autofill) by RFPzen. A free extension that fills questionnaires in web forms from your approved answers. |

[SKILL.md](skills/security-questionnaire/SKILL.md) · [Full example: A bank’s 15 questions, 10 answered and 4 sent to owners](skills/security-questionnaire/examples/fill-bank-questionnaire.md) · [Page](https://avo42.com/b2b-skills/security-questionnaire/) · [ZIP](dist/security-questionnaire.zip)
</details>

### Get found
LinkedIn, directories, your website and AI search.
<details>
<summary><b><code>linkedin-optimizer</code></b> 🌐: Rewrite a company page or a salesperson's profile, then fill it in for you in the browser.</summary>
<br>
<img src="assets/demos/linkedin-optimizer.gif" alt="Demo of LinkedIn optimizer" width="720">

| | |
|---|---|
| **Plain prompt** | Text you have to paste into LinkedIn field by field. |
| **With the skill** | Audits the page, writes within LinkedIn's limits, then fills each field in your browser and asks before every save. |
| **When** | Once, then every quarter, and before an outreach push. · uses: Browser |
| **Try** | `Fix our LinkedIn company page: <linkedin url>, our site is <website>. We want more demo requests from operations managers.` |
| **Related** | [RFPzen](https://rfpzen.com/). The site this example was written from. |

[SKILL.md](skills/linkedin-optimizer/SKILL.md) · [Full example: RFPzen’s company page](skills/linkedin-optimizer/examples/rfpzen-company-page.md) · [Page](https://avo42.com/b2b-skills/linkedin-optimizer/) · [ZIP](dist/linkedin-optimizer.zip)
</details>
<details>
<summary><b><code>directory-listing</code></b> 🌐: Get listed on the B2B directories worth it, with your pricing, submitted in your browser with your OK.</summary>
<br>
<img src="assets/demos/directory-listing.gif" alt="Demo of Directory listing" width="720">

| | |
|---|---|
| **Plain prompt** | A "top 50 directories" list from memory, half of them paid or nofollow. |
| **With the skill** | 137 directories from real submission batches, with link type, badge gates and cost, one consistent listing pack, and a submission log. |
| **When** | At launch, then when you change pricing. · uses: Browser |
| **Try** | `List our product on the B2B directories that matter. Site: <url>, pricing: <url>.` |
| **Related** | [RFPzen](https://rfpzen.com/). The product listed in this example. |

[SKILL.md](skills/directory-listing/SKILL.md) · [Full example: RFPzen on B2B directories](skills/directory-listing/examples/rfpzen-listing-pack.md) · [Page](https://avo42.com/b2b-skills/directory-listing/) · [ZIP](dist/directory-listing.zip)
</details>
<details>
<summary><b><code>visibility-check</code></b>: Does your page convince a buyer, and does ChatGPT recommend you? Traffic lights and five fixes.</summary>
<br>
<img src="assets/demos/visibility-check.gif" alt="Demo of Visibility check" width="720">

| | |
|---|---|
| **Plain prompt** | Generic SEO tips. |
| **With the skill** | Quotes your page, checks robots.txt for AI crawlers, runs 10 buyer questions, and gives ready rewrites ranked by impact. |
| **When** | Before a campaign, and monthly for AI search. |
| **Try** | `Check our landing page <url> and whether ChatGPT recommends us. Competitors: <a>, <b>.` |
| **Related** | [Armiqo](https://armiqo.com/). Key account management for agencies, in Slack and Teams. |

[SKILL.md](skills/visibility-check/SKILL.md) · [Full example: A young product that AI doesn’t know yet](skills/visibility-check/examples/early-product-ai-search.md) · [Page](https://avo42.com/b2b-skills/visibility-check/) · [ZIP](dist/visibility-check.zip)
</details>

### Know the market, show proof
Competitors on one screen, case studies clients approve.
<details>
<summary><b><code>competitor-analysis</code></b>: See where you stand: price against what each plan really does, whether your prices hold up, and what to say in a deal.</summary>
<br>
<img src="assets/demos/competitor-analysis-map.svg" alt="Demo of Competitor analysis" width="720">

| | |
|---|---|
| **Plain prompt** | A list of names from memory, with prices that may be years old. |
| **With the skill** | Reads every pricing page itself, prices each plan for your team size and checks your own prices against every match. Facts without a source or a date are refused. |
| **When** | Every quarter, and before a pricing or positioning change. |
| **Try** | `Full competitor analysis for us: <website>, we sell <what> to <whom> in <markets>. Are we priced right? Known rivals: <a>, <b>.` |
| **Related** | [RFPzen comparison pages](https://rfpzen.com/compare) by RFPzen. How we compare RFPzen with other tools in public. |

[SKILL.md](skills/competitor-analysis/SKILL.md) · [Full example: an invented agency tool and its 6 rivals](skills/competitor-analysis/examples/full-sample-agency-tools.md) · [Page](https://avo42.com/b2b-skills/competitor-analysis/) · [ZIP](dist/competitor-analysis.zip)
</details>
<details>
<summary><b><code>case-study-from-call</code></b>: A client interview becomes a case study in three lengths, a branded one-page PDF and the approval email.</summary>
<br>
<img src="assets/demos/case-study-from-call.gif" alt="Demo of Case study from a call" width="720">

| | |
|---|---|
| **Plain prompt** | A draft that sounds like marketing and invents numbers. |
| **With the skill** | Interview questions first, the client's own numbers and quotes only, a branded one-pager and an approval checklist. |
| **When** | After every project worth talking about. · uses: Meeting notes |
| **Try** | `Here's the transcript of my call with <client>. Write the case study; they're OK being named.` |
| **Related** | [Free referral email generator](https://armiqo.com/free-tools/referral-request-email-generator/) by Armiqo. Ask the same happy client for an introduction. |

[SKILL.md](skills/case-study-from-call/SKILL.md) · [Full example: A carrier portal that cut 600 emails a month to under 100](skills/case-study-from-call/examples/carrier-portal.md) · [Page](https://avo42.com/b2b-skills/case-study-from-call/) · [ZIP](dist/case-study-from-call.zip)
</details>

## Chains

Skills hand over to each other, so one conversation can go from a lead to a sent offer:

| Chain | Steps |
|---|---|
| **From tender to bid** | `tender-finder` → `tender-go-no-go` → `proposal-creator` |
| **From call to offer** | `meeting-prep` → `call-follow-up` → `proposal-creator` |
| **From happy client to new client** | `key-account-review` → `case-study-from-call` → `proposal-creator` |

## Rules every skill follows

| Rule | Why |
|---|---|
| **No invented facts.** Every company fact, tender, price and quote has a source and a date; gaps say `[add …]` or "unknown". | A wrong number in front of a client costs more than a blank. |
| **You send, post, submit and save.** Skills draft; browser skills ask before every save. | Your name is on it. |
| **Public sources and your own apps only.** No scraping behind logins, no personal emails or phones. | Respect for people and GDPR. |
| **Plain words.** Jargon is explained the first time. | Built for busy people, not prompt engineers. |

## FAQ

**Do I need to code?** No. Upload a ZIP in Claude and ask in plain words.

**Why only 12?** The first version had 21. Several were little more than a good prompt, so they were merged or dropped. What's left does something a chat can't do on its own.

**Will it send emails or post for me?** No. It drafts. Browser skills fill in fields and wait for your "save" each time.

**Is my client data safe?** Skills run in your own AI account and read only what you connect or paste. They're told to keep client data inside the conversation.

**Where does the account-management playbook come from?** From [Armiqo Brain](https://github.com/matt-warchol/armiqo-brain) (MIT): how account management was run at a software agency that grew to 110 people. Connect the full Brain as an MCP server: `https://armiqo.com/mcp/`.

**You sell RFPzen and Armiqo. Is this an ad?** Partly, and honestly so. The tender skills work on their own; RFPzen does it daily across many portals. The account skill works on its own; Armiqo turns it into a weekly routine in Slack and Teams.

## Related

| Project | What |
|---|---|
| [RFPzen](https://rfpzen.com) | Public tenders that fit your company, every day, with a plan to win. |
| [Armiqo](https://armiqo.com) | Key account management for agencies, inside Slack and Teams. |
| [Armiqo Brain](https://github.com/matt-warchol/armiqo-brain) | The account-management playbook as a free MCP server. |
| [launch-check](https://github.com/matt-warchol/launch-check) | Website launch, SEO and conversion checks for coding agents. |

## Contributing

Open an issue with the prompt and what went wrong. New skills are welcome if they do something a plain prompt can't, and come with a real example. Run `node scripts/validate.mjs` and `python3 scripts/pack.py` before a pull request.

## License

MIT © 2026 [Matt Warcholinski](https://avo42.com) · [LinkedIn](https://www.linkedin.com/in/mwarcholinski/) · [X](https://x.com/mwarcholinski)
