# Example: filling a bank's vendor security questionnaire

> Test run on 15 Dec 2026 with **sample** files: `sample-questionnaire.xlsx` (15 questions, made up) and `sample-sources.md` (a made-up company's policy, certificate, trust page, DPA and an old questionnaire). The answers were written into the same workbook with code: `sample-questionnaire-filled.xlsx`.

## Input

> Fill in this vendor security questionnaire from the bank. Use our policy, ISO certificate, trust page, DPA and last year's questionnaire. Anything unclear goes to our CTO.

## Output

**15 questions · 10 answered · 1 to review · 4 for owners (CTO 2, legal 1, HR 1).** Filled file: `sample-questionnaire-filled.xlsx` (same sheet; added Status and Source columns).

### Review
| ID | Question | Draft answer | Why review |
|---|---|---|---|
| 3.3 | Sub-processors | AWS, Google Workspace, Atlassian, Slack | From the trust page (Sep 2026); confirm nothing was added since. |

### Ask owners
| ID | Owner | Question for them |
|---|---|---|
| 5.1 | CTO | Our last recorded DR test is Nov 2024. Was there a test in 2025 or 2026? Date and result? |
| 5.2 | CTO | What RPO and RTO do we commit to for the service? |
| 6.1 | Legal | The bank asks for breach notice within **24h**; our DPA says **48h**. Do we accept 24h for this client, or answer "No, 48h" as drafted? |
| 7.2 | HR | Do we run background checks on new hires? For which roles? |

### Messages to send (ready to paste)
**To the CTO:** "Hi, the bank's security questionnaire has two open points for you: (1) date and result of our latest disaster recovery test (the last on record is Nov 2024), (2) our RPO/RTO. Can you reply by **Thursday**? Thanks."
**To legal:** "Hi, the bank wants personal-data breach notification within **24 hours**; our DPA says 48 hours. Can we agree to 24h for them, or do we keep 48h? Need an answer by **Thursday**."
**To HR:** "Hi, quick one for a client questionnaire: do we do background checks on new hires, and for which roles?"

### What the skill refused to do
- Did **not** answer "Yes" to SOC 2 (no report exists); answered "No" and pointed to ISO 27001.
- Did **not** accept the 24-hour breach notice; flagged it for legal.
- Marked the DR answer "Partial" because the only evidence is older than 12 months.

### Answer library (saved for next time)
`question → approved answer → source → date`: rows 1.1–7.1 with status Answered, ready to reuse once legal and the CTO close the open points.
