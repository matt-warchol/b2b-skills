# Example: rfpzen.com homepage

> Test run on 15 Dec 2026 on a real page, read as text. PageSpeed and the phone-width view were not run in this test (no browser rendering), so those rows say "not checked".

## Input

> Check our landing page https://rfpzen.com. It's for sales leads at IT and software companies; we want free sign-ups ("Get 10 leads free").

## Output

**The message is clear and the main button is strong; the page proves the product with a demo company instead of real customers, and the price stays hidden.**

| Check | Status | What we saw | Fix |
|---|---|---|---|
| 5-second test | ✅ | H1 "Warm B2B leads. Already published." + "Public bodies and large companies post what they want to buy, with a budget and a deadline." | Say who it's for in the subline (IT/software companies). |
| One clear next step | ✅ | "Get 10 leads free" + "See how it works"; "Free forever. No card needed." | Keep; repeat the main button after the demo section. |
| Proof | ⚠️ | Founder story (agency grown to 110 and sold), "IT Tender Index: 2,998 public IT tenders in Europe", ISO 27001 and WCAG badges. Dashboard numbers belong to a fictional demo company. No customer logos or quotes. | Add 1–2 real user quotes or "used by" names as soon as allowed; label the demo company clearly near the numbers. |
| Objections answered | ⚠️ | FAQ "Questions, answered. In plain words."; paid prices only on /pricing. | Show the starting price near the button ("Free, paid plans from €X/month"). |
| Mobile | not checked | – | Open at phone width: check the button is above the fold. |
| Speed | not checked | – | Run pagespeed.web.dev, mobile. |
| Contact works | ✅ | hi@rfpzen.com, Trust Center, DPA | – |
| Search basics | ✅ | Title "RFPzen \| Warm B2B leads from public tenders, RFPs and RFQs" (~58 chars) and a meta description that mentions the free offer | Add "for IT companies" to the title if that is the core segment. |
| Legal basics | ⚠️ | Privacy, Terms, DPA, cookie settings; no company name or address in the footer | Add the legal entity and address. |

**Top 5 fixes**
1. **Name the buyer in the subheadline.** Option: "Public bodies and large companies post what they want to buy. RFPzen shows IT and software companies the ones they can win." 
2. **Real proof near the top:** one customer quote with name, role, company (when approved); until then, "[add customer quote]".
3. **Price next to the button:** "Free forever · paid plans from [€X]/month".
4. **Label the demo:** under the dashboard numbers: "Demo data for a sample company, Tidewell Software."
5. **Footer:** add the legal company name and address.

**Note for the web person:** hero subline (text), add a quote block under the hero, a price line under the main button, a caption under the demo panel, footer company details.
