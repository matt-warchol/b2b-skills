# Example: a Polish software house, Poland + EU institutions

> Test run on 15 Dec 2026 with real TED data (TED search API, called from a browser tab). The company is a sample profile; the tenders are real notices. Check each notice before acting: deadlines and documents change.

## Input

> Find public tenders for our company: we build custom web and mobile apps and e-services for public-sector clients, 60 people, Poland. Look in Poland and at the EU institutions.

## Output

Found **39 open notices** in the software categories for Poland and the EU institutions with a deadline between 29 Dec 2026 and 31 Mar 2027 (from 202 in the wider IT categories). Here are the best 10. Searched: 15 Dec 2026.

| # | Tender (what they buy) | Buyer · country | Value | Deadline | Label | Why it fits |
|---|---|---|---|---|---|---|
| 1 | [Online safety application](https://ted.europa.eu/en/notice/-/detail/825442-2026) | European Commission, DG CNECT · BE | €1,350,000 | 1 Feb 2027 | **Bid** | Build of a public-facing app; 24-month contract, scored on price and quality. |
| 2 | [E-services for residents and digitising back-office processes](https://ted.europa.eu/en/notice/-/detail/822532-2026) | Powiat Tarnogórski · PL | PLN 4,354,233 | 4 Jan 2027 | **Bid** | Exactly the work: build and publish public e-services plus integration. Tight deadline. |
| 3 | [Digital repository with a portal and app](https://ted.europa.eu/en/notice/-/detail/840767-2026) | Muzeum Getta Warszawskiego · PL | not stated | 11 Jan 2027 | **Bid** | Portal + application build for a museum. |
| 4 | [Digitising records and supplying public e-services](https://ted.europa.eu/en/notice/-/detail/853045-2026) | Miasto Jastrzębie-Zdrój · PL | PLN 6,560,550 | 13 Jan 2027 | **Maybe** | E-services fit; check how much is scanning and hardware. |
| 5 | [Better Internet for Kids platform – EU coordination](https://ted.europa.eu/en/notice/-/detail/810844-2026) | European Commission, DG CNECT · BE | €4,050,000 | 13 Jan 2027 | **Maybe** | Runs an EU portal, but much of the work is community coordination: needs a partner. |
| 6 | [Support, service and development of an NFZ system](https://ted.europa.eu/en/notice/-/detail/829956-2026) | Narodowy Fundusz Zdrowia · PL | PLN 831,600 | 30 Dec 2026 | **Maybe** | Development work on an existing system; an incumbent likely knows it best. |
| 7 | [Mobile app for geotagged photos for farmers](https://ted.europa.eu/en/notice/-/detail/810928-2026) | Service public de Wallonie · BE | not stated | 7 Jan 2027 | **Maybe** | Mobile app as a service for 4 years; documents in French. |
| 8 | [VR multimedia application](https://ted.europa.eu/en/notice/-/detail/821070-2026) | Zespół Jednostek Edukacyjnych (Małopolska) · PL | not stated | 29 Dec 2026 | **Maybe** | App build, but VR is a niche skill. |
| 9 | [System access for handling scholarship applications](https://ted.europa.eu/en/notice/-/detail/829296-2026) | Województwo Łódzkie · PL | not stated | 4 Jan 2027 | **Maybe** | Looks like a ready system as a service; fits only with your own product. |
| 10 | [Service and development of the TRIVA ERP](https://ted.europa.eu/en/notice/-/detail/828859-2026) | Muzeum Narodowe w Krakowie · PL | PLN 6,208,160 | 29 Dec 2026 | **Maybe** | Large, but tied to one ERP product; likely for its vendor or partners. |

Values are the buyer's estimates or caps, not revenue.

**Top 3 to open first**
1. #2 Powiat Tarnogórski: closest fit; the deadline is 4 Jan, so decide this week.
2. #1 DG CNECT online safety app: good size, scored on quality too; questions close 22 Jan.
3. #3 Muzeum Getta Warszawskiego: portal + app, a strong reference for later.

**Next step:** run `tender-go-no-go` on #2 today.

**Search profile**
- Sells: custom web and mobile apps and e-services for public-sector clients.
- Phrases: software development, web application, mobile app, e-services, portal / wytworzenie oprogramowania, aplikacja mobilna, e-usługi, portal, rozwój systemu.
- CPV: 72200000, 72210000, 72212000, 72230000, 72260000, 72262000 (software programming, development and related services).
- Countries: Poland + EU institutions (BE, LU).
- Exclude: hardware supply, licences only, medical devices, construction.

For daily alerts across many portals with a profile that learns from your "not for us" clicks: RFPzen (rfpzen.com).

## What the test taught us (now in SKILL.md)

- TED's pages load by script; plain fetching returned empty pages. Web search mostly found old notices.
- The TED search API worked from a browser tab and returned clean, current data.
- Without an upper deadline, long-running purchasing systems (deadlines in 2028) fill the list.
