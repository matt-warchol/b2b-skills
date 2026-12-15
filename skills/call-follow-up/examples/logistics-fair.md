# Example: 8 contacts from a trade fair stand

> Test run on 15 Dec 2026 with a **sample** badge export (made-up people and companies). Offer: custom software for logistics companies. All contacts were scanned at the stand.

## Input

> Here's the scan export from our stand at the logistics fair (10–11 Dec) plus my notes. Sort them and write the follow-ups. We promised the "Carrier portal checklist" PDF to anyone who asked.

```
first,last,role,company,email,note
Anna,Kowal,Head of Operations,Baltic Freight,a.kowal@balticfreight.example,asked price for carrier portal, wants before Q2, send checklist
Tom,Berg,IT Manager,Nordline Transport,tom.berg@nordline.example,SAP + legacy tracking, demo?
Lisa,Meyer,Student,TU Hamburg,,thesis on logistics apps
Jan,Nowak,CEO,Fastroute,jan@fastroute.example,nice chat, 40 trucks, not now
Eva,Lind,Procurement,Scanlog,eva.lind@scanlog.example,tender for tracking platform in Feb?
Marc,Duval,Sales,CloudTMS,marc@cloudtms.example,selling TMS to us
Piotr,Zieliński,COO,Vistula Cargo,p.zielinski@vistulacargo.example,checklist pls
Kim,Holm,Dispatcher,Nordline Transport,kim.holm@nordline.example,
```

## Output

**8 contacts → 3 hot, 2 warm, 3 later. Send the 3 hot emails today.**

| Tier | Name | Role · Company | What we talked about | First email |
|---|---|---|---|---|
| Hot | Anna Kowal | Head of Operations · Baltic Freight | price for a carrier portal, wants it before Q2 | **Subject:** Carrier portal checklist + price ranges · "Hi Anna, great to meet you at the stand. As promised, here's the **Carrier portal checklist**. You asked about price: portals like the one you described usually land in [range – add]. To give you a real number, **could we do 30 minutes on Thursday or Friday next week?** Before Q2 is doable if we start in January." |
| Hot | Tom Berg | IT Manager · Nordline Transport | SAP + legacy tracking, asked for a demo | **Subject:** Demo: tracking on top of SAP · "Hi Tom, thanks for the chat about SAP and your legacy tracking. **Can I show you a 30-minute demo** of how we connected tracking to SAP for a similar fleet? **Tue 13:00 or Wed 10:00?** Happy to include your dispatch lead." |
| Hot | Eva Lind | Procurement · Scanlog | possible tender for a tracking platform in Feb | **Subject:** Tracking platform tender in February · "Hi Eva, you mentioned a possible tender in February. **Could you add us to the list of suppliers to be notified**, or point me to where it will be published? If there's a market consultation before, we'd be glad to take part." |
| Warm | Piotr Zieliński | COO · Vistula Cargo | asked for the checklist | **Subject:** The checklist you asked for · "Hi Piotr, here's the **Carrier portal checklist** from the fair. Which of the 10 points is hardest for Vistula Cargo today? Happy to share how others solved it." |
| Warm | Jan Nowak | CEO · Fastroute | nice chat, 40 trucks, "not now" | **Subject:** Good to meet you · "Hi Jan, thanks for the chat. I know it's not the right time; I'll send one useful thing in spring. **When would be a better moment to talk, Q2 or later?**" |
| Later | Kim Holm | Dispatcher · Nordline Transport | no note | Mention in Tom's thread; no separate email. |
| Later | Lisa Meyer | Student · TU Hamburg | thesis | Optional: a friendly reply with public material; not in the sales pipeline. |
| Later | Marc Duval | Sales · CloudTMS | selling to us | No sales follow-up; pass to whoever buys tools, if relevant. |

**3-touch plan**
- **16 Dec (day 1):** the 5 emails above.
- **19 Dec (day 4):** LinkedIn connect for the 3 hot contacts, with one line about the fair.
- **5 Jan (day 10, after the holidays):** a useful follow-up: a short example of a carrier portal rollout, not "just checking in".

**CRM import**
```
first_name,last_name,role,company,email,tier,event,notes,next_step,next_step_date
Anna,Kowal,Head of Operations,Baltic Freight,a.kowal@balticfreight.example,hot,Logistics fair Dec 2026,carrier portal price; before Q2,call,2026-12-22
Tom,Berg,IT Manager,Nordline Transport,tom.berg@nordline.example,hot,Logistics fair Dec 2026,SAP + legacy tracking; demo,demo,2026-12-22
Eva,Lind,Procurement,Scanlog,eva.lind@scanlog.example,hot,Logistics fair Dec 2026,tracking platform tender Feb?,ask tender details,2026-12-16
Piotr,Zieliński,COO,Vistula Cargo,p.zielinski@vistulacargo.example,warm,Logistics fair Dec 2026,checklist,send checklist,2026-12-16
Jan,Nowak,CEO,Fastroute,jan@fastroute.example,warm,Logistics fair Dec 2026,40 trucks; not now,check back,2027-04-01
Kim,Holm,Dispatcher,Nordline Transport,kim.holm@nordline.example,later,Logistics fair Dec 2026,with Tom Berg,,
```

Note: all contacts were scanned at the stand. Lisa has no email and Marc is a vendor; both left out of the import.
