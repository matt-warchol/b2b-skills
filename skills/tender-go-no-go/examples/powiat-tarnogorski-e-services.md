# Example: e-services tender, Powiat Tarnogórski (Poland)

> Test run on 15 Dec 2026 on a real notice ([TED 822532-2026](https://ted.europa.eu/en/notice/-/detail/822532-2026)), read from the notice's official XML. The bidder is a sample company. The full tender documents (SWZ) on platformazakupowa.pl were not opened in this test, so some rows say "check SWZ".

## Input

> Should we bid on this? https://ted.europa.eu/en/notice/-/detail/822532-2026
> We're a 60-person software house in Poland: custom web/mobile apps and e-services for public clients, ~PLN 25M revenue, ISO 27001. Two references: a citizen portal for a city (PLN 2.1M) and a permits e-service with payments and national login (PLN 1.4M). No geodesy work.

## Output

**GO WITH A PARTNER (10/16)** – the e-services part is our work, but the buyer wants a reference in geodetic-register software that we don't have.

**Why**
- The core is building public e-services with a map component, payments and national login: a strong fit.
- One required reference is software for a geodetic and cartographic register (PLN 1.7M+). We have none: a partner who builds geodetic systems would need to bring it.
- Price is 60% of the score; the other 40% is guarantee periods, not quality of the solution. Hard to win on expertise.
- The order is classed as "supplies" and scores a hardware warranty: there is IT hardware in scope to buy and deliver.
- Deadline 4 Jan 2027, 12:00, over the holidays: short time to form a partnership.

**Facts**

| Item | What the notice says | Where |
|---|---|---|
| What | Build and publish public e-services, digitise data, extend the geodetic system, integration of registers | Description |
| Buyer | Powiat Tarnogórski, via platformazakupowa.pl/pn/tarnogorski | Buyer, BuyerProfile |
| Value | PLN 4,354,233.33 (estimate) | Lot value |
| Funding | EU regional funds, FE Śląskie 2021–2027 | Description |
| Bid deadline | 4 Jan 2027, 12:00 | Tendering terms |
| Scoring | Price 60 · user-support guarantee period 30 · hardware warranty 10 | Award criteria |
| Must-haves | 1 reference: geodetic-register software build/extension (PLN 1.7M+); 1 reference: 5+ public e-services at maturity level 4–5 with domain database, map, payments and national login (PLN 1.7M+); project manager with 5+ years (2+ in IT projects); other key staff | Selection conditions (notes) |
| Penalties, liability, IP | check SWZ | – |
| Question deadline | check SWZ (under Polish law, usually questions sent at least 14 days before the bid deadline must be answered: about 21 Dec) | – |

**Knock-out check**

| Must-have | Status |
|---|---|
| E-services reference, 5+ services, level 4–5, PLN 1.7M+ | ❓ our permits project is PLN 1.4M and maybe fewer than 5 services – check |
| Geodetic-register software reference, PLN 1.7M+ | ❌ fixable with a partner (geodesy software vendor) |
| Project manager 5 yrs / 2 yrs IT | ✅ |
| Hardware delivery | ✅ via a reseller, but adds margin risk |

**Score**

| Factor | 0–2 |
|---|---|
| Scope fit | 2 |
| Eligibility | 0 |
| Matching references | 1 |
| Time and people before 4 Jan | 1 |
| Scoring not only price | 1 |
| Competition (geodesy incumbents likely) | 1 |
| Commercial risk (hardware + fixed price) | 1 |
| Strategic value (county e-services, repeatable) | 2 |
| **Total** | **10/16** (borderline: a human decision) |

**Effort:** medium, about 10–15 person-days with a partner: sales lead, delivery lead, a geodesy partner, finance for hardware pricing.

**Next 3 steps**
1. **By 17 Dec:** call 1–2 geodetic software vendors about a joint bid or subcontract (they bring the geodesy reference).
2. **By 18 Dec:** download the SWZ, check penalties, the question deadline and whether our e-services reference qualifies.
3. **By 21 Dec:** send questions to the buyer (below), then decide GO/NO-GO on 22 Dec.

**Questions for the buyer:** whether e-services and geodesy references may come from different consortium members; whether "5 e-services" can be counted across two contracts; what the hardware scope is.

### Questions for the buyer (step 5)

**Channel:** messages on platformazakupowa.pl/pn/tarnogorski (the platform named in the notice).
**Deadline for questions:** check the SWZ. Under Polish law the buyer must usually answer questions received at least 14 days before the bid deadline (4 Jan 2027), so send by **21 Dec 2026**.
**Language:** Polish.

1. [Warunki udziału, zdolność techniczna, pkt a) i–ii] Czy Zamawiający dopuszcza wykazanie doświadczenia określonego w pkt i. oraz pkt ii. przez różnych członków konsorcjum, przy czym każdy z warunków spełni w całości jeden z członków?
   → **Open:** lets us split the references with the geodesy partner.
2. [pkt a) ii] Czy Zamawiający uzna za spełnienie warunku wykonanie co najmniej 5 e-usług publicznych na 4 lub 5 poziomie dojrzałości w ramach nie więcej niż dwóch zamówień, o łącznej wartości nie mniejszej niż 1 700 000 zł brutto?
   → **Open:** our single e-services project is under PLN 1.7M.
3. [pkt a) ii] Czy przez „integrację z usługą płatności” Zamawiający rozumie integrację z dowolnym operatorem płatności elektronicznych, czy wyłącznie z określonym rozwiązaniem? Jeśli z określonym, prosimy o wskazanie którym.
   → **Clarify:** avoid a hidden product requirement.
4. [Przedmiot zamówienia, sprzęt] Prosimy o potwierdzenie pełnej listy sprzętu informatycznego objętego zamówieniem (rodzaj, ilość, minimalne parametry) oraz wymaganego miejsca dostawy.
   → **Clarify:** hardware drives price and risk.
5. [Przedmiot zamówienia, system geodezyjny] Prosimy o wskazanie nazwy, wersji i producenta obecnie używanego systemu do prowadzenia zasobu geodezyjnego oraz potwierdzenie, czy Zamawiający posiada prawa (licencje, kody źródłowe, dokumentację) umożliwiające jego rozbudowę przez innego wykonawcę.
   → **Open:** shows whether only the current vendor can realistically do it.
6. [Kryteria oceny, GWS] Prosimy o doprecyzowanie, jaki zakres usług obejmuje „gwarancja wsparcia użytkowników” (godziny, kanały, czasy reakcji) oraz jaki jest maksymalny punktowany okres.
   → **Clarify:** 30% of the score depends on it.
7. [Termin realizacji] Czy Zamawiający przewiduje możliwość wydłużenia terminu realizacji w przypadku opóźnień po stronie podmiotów zewnętrznych (np. węzeł krajowy, dostawca systemu dziedzinowego)?
   → **Clarify:** limits penalty risk.
8. [Termin składania ofert] Z uwagi na okres świąteczny oraz zakres zamówienia, czy Zamawiający rozważy przedłużenie terminu składania ofert o 14 dni?
   → **Open:** more time to form the partnership.

Send through the platform before **21 Dec 2026**. Answers are published to all bidders.
