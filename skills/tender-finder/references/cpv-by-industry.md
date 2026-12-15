# CPV codes by industry

CPV (Common Procurement Vocabulary) is the EU's list of category codes. Buyers tag every tender with one main code and often several extra ones. Search by the codes below **and** by phrases in the buyer's language: tags are often too broad or wrong.

Codes are hierarchical: a code ending in zeros covers everything under it (72200000 includes 72230000). Check any code in the official CPV list on TED (ted.europa.eu, "CPV" browser) before you rely on it. Presets match `scripts/ted_search.py --industry`.

| Preset | Codes | What they cover |
|---|---|---|
| software | 72000000 · 72200000 · 72210000 · 72212000 · 72230000 · 72260000 · 72262000 · 72263000 · 48000000 | IT services; software programming and consultancy; application software; custom software development; software-related, development and implementation services; software packages and information systems |
| it-consulting | 72220000 · 72224000 · 72600000 · 72590000 | systems and technical consultancy; project management consultancy; computer support and consultancy; computer-related professional services |
| data-ai | 72300000 · 72310000 · 72316000 · 72320000 | data services; data processing; data analysis; databases |
| cybersecurity | 72212730 · 48730000 · 72800000 | security software development; security software packages; computer audit and testing |
| web-marketing | 72413000 · 79340000 · 79341000 · 79342000 · 79416000 | website design; advertising and marketing; advertising; marketing; public relations |
| training | 80500000 · 80510000 · 80530000 · 80533100 | training; specialist training; vocational training; computer training |
| engineering | 71300000 · 71310000 · 71320000 · 71600000 | engineering services; consultative engineering; engineering design; technical testing and analysis |
| consulting | 79400000 · 79410000 · 79411000 · 79415200 | business and management consultancy; general management; design consultancy |
| research | 73000000 · 73100000 · 73200000 | R&D services; research and experimental development; R&D consultancy |
| translation | 79530000 · 79540000 | translation; interpretation |
| events | 79950000 · 79952000 · 79956000 | exhibitions, fairs and congresses; event services; fair and exhibition organisation |

## Phrases in buyers' languages (examples for software)

| Language | Phrases |
|---|---|
| English | software development, web application, mobile application, e-services, portal, system maintenance and development |
| Polish | wytworzenie oprogramowania, aplikacja mobilna, e-usługi, portal, rozwój systemu, utrzymanie i rozwój |
| German | Softwareentwicklung, Webanwendung, mobile App, Online-Dienste, Portal, Weiterentwicklung |
| French | développement logiciel, application web, application mobile, services en ligne, portail, maintenance évolutive |
| Spanish | desarrollo de software, aplicación web, aplicación móvil, servicios electrónicos, portal, mantenimiento evolutivo |
| Dutch | softwareontwikkeling, webapplicatie, mobiele app, e-diensten, portaal, doorontwikkeling |

## Lessons from testing

- Titles carry the main CPV label first ("Poland – Software package and information systems – …"); the real subject is after the second dash.
- Many "software" tenders are licence purchases or hardware; exclude words like licence, purchase, supply, anti-virus when you sell services.
- Tenders that fit often sit under odd main codes (a portal under "Database and operating software package"). Search a wider code family, then filter by phrase.
