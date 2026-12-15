#!/usr/bin/env python3
"""Search open EU public tenders on TED (ted.europa.eu) with its free search API. No key needed.

Usage:
  python3 ted_search.py --cpv 72200000 72230000 72262000 --countries POL DEU --days 7 90
  python3 ted_search.py --industry software --countries POL BEL LUX --csv tenders.csv
  python3 ted_search.py --industry software --countries POL --print-js   # run in a browser tab instead

--days A B   keep notices whose bid deadline is between A and B days from today (default 7 90).
             The upper bound matters: long-running purchasing systems (deadlines years away) flood results.
--industry   a preset from references/cpv-by-industry.md (software, it-consulting, data-ai,
             cybersecurity, web-marketing, training, engineering, consulting, research, translation, events).
--print-js   prints a JavaScript snippet to paste into a browser tab open on ted.europa.eu
             (use it when your environment cannot call api.ted.europa.eu directly).

Output: a table (or CSV) with publication number, title, buyer, country, deadline, estimated value and link.
Values are the buyer's estimates or caps, not revenue. Always open the notice before acting on it.
"""
import argparse
import csv
import datetime as dt
import json
import sys
import time
import urllib.error
import urllib.request

API = "https://api.ted.europa.eu/v3/notices/search"
LINK = "https://ted.europa.eu/en/notice/-/detail/{}"
FIELDS = ["publication-number", "notice-title", "buyer-name", "buyer-country",
          "deadline-receipt-tender-date-lot", "estimated-value-lot", "estimated-value-cur-lot"]

# Keep in sync with references/cpv-by-industry.md
INDUSTRIES = {
    "software": ["72000000", "72200000", "72210000", "72212000", "72230000", "72260000", "72262000", "72263000", "48000000"],
    "it-consulting": ["72220000", "72224000", "72600000", "72590000"],
    "data-ai": ["72300000", "72310000", "72316000", "72320000"],
    "cybersecurity": ["72212730", "48730000", "72800000"],
    "web-marketing": ["72413000", "79340000", "79342000", "79341000", "79416000"],
    "training": ["80500000", "80510000", "80533100", "80530000"],
    "engineering": ["71300000", "71310000", "71320000", "71600000"],
    "consulting": ["79400000", "79410000", "79411000", "79415200"],
    "research": ["73000000", "73100000", "73200000"],
    "translation": ["79530000", "79540000"],
    "events": ["79950000", "79952000", "79956000"],
}


def build_query(cpv, countries, days):
    today = dt.date.today()
    lo = (today + dt.timedelta(days=days[0])).strftime("%Y%m%d")
    hi = (today + dt.timedelta(days=days[1])).strftime("%Y%m%d")
    q = f"(classification-cpv IN ({' '.join(cpv)})) AND (notice-type IN (cn-standard cn-social))"
    if countries:
        q += f" AND (buyer-country IN ({' '.join(countries)}))"
    q += f" AND (deadline-receipt-tender-date-lot >= {lo}) AND (deadline-receipt-tender-date-lot <= {hi})"
    return q


def body(query, page):
    return {"query": query, "fields": FIELDS, "limit": 100, "page": page,
            "scope": "ACTIVE", "paginationMode": "PAGE_NUMBER"}


def text(v):
    if not v:
        return ""
    if isinstance(v, dict):
        v = v.get("eng") or next(iter(v.values()))
    if isinstance(v, list):
        v = " | ".join(map(str, v))
    return str(v)


def first(v):
    return v[0] if isinstance(v, list) and v else (v or "")


def rows(notices):
    for n in notices:
        title = text(n.get("notice-title"))
        parts = title.split(" – ")  # "Country – CPV label – real title"
        title = " – ".join(parts[2:]) if len(parts) >= 3 else parts[-1]
        yield {
            "id": n.get("publication-number", ""),
            "title": title,
            "buyer": text(n.get("buyer-name")),
            "country": ",".join(n.get("buyer-country") or []),
            "deadline": str(first(n.get("deadline-receipt-tender-date-lot")))[:10],
            "value": first(n.get("estimated-value-lot")),
            "currency": first(n.get("estimated-value-cur-lot")),
            "link": LINK.format(n.get("publication-number", "")),
        }


def search(query, max_pages):
    out, total = [], None
    for page in range(1, max_pages + 1):
        req = urllib.request.Request(API, data=json.dumps(body(query, page)).encode(),
                                     headers={"Content-Type": "application/json"})
        for attempt in range(4):  # TED answers 429 when called too fast
            try:
                with urllib.request.urlopen(req, timeout=60) as r:
                    data = json.load(r)
                break
            except urllib.error.HTTPError as e:
                if e.code != 429 or attempt == 3:
                    raise
                time.sleep(3 * (attempt + 1))
        total = data.get("totalNoticeCount", total)
        batch = data.get("notices") or []
        out.extend(batch)
        if len(batch) < 100:
            break
    return total, out


JS = """// Paste in the console (or run as page JavaScript) on a tab open at https://ted.europa.eu
const q = {query};
let all = [];
for (let p = 1; p <= 3; p++) {{
  const r = await fetch("{api}", {{method: "POST", headers: {{"Content-Type": "application/json"}},
    body: JSON.stringify({{query: q, fields: {fields}, limit: 100, page: p, scope: "ACTIVE", paginationMode: "PAGE_NUMBER"}})}});
  const j = await r.json(); all = all.concat(j.notices || []); if ((j.notices || []).length < 100) break;
}}
const t = (o) => {{ if (!o) return ""; const v = o.eng || Object.values(o)[0]; return Array.isArray(v) ? v.join(" | ") : v; }};
all.map(n => [n["publication-number"], t(n["notice-title"]).split(" – ").slice(2).join(" – ") || t(n["notice-title"]), t(n["buyer-name"]),
  (n["buyer-country"] || []).join(), ((n["deadline-receipt-tender-date-lot"] || [])[0] || "").slice(0, 10),
  (n["estimated-value-lot"] || [])[0] || "", (n["estimated-value-cur-lot"] || [])[0] || ""].join(" | ")).join("\\n");
"""


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--cpv", nargs="*", default=[])
    ap.add_argument("--industry", choices=sorted(INDUSTRIES))
    ap.add_argument("--countries", nargs="*", default=[], help="3-letter codes, e.g. POL DEU FRA; EU institutions: BEL LUX")
    ap.add_argument("--days", nargs=2, type=int, default=[7, 90], metavar=("MIN", "MAX"))
    ap.add_argument("--exclude", nargs="*", default=["licence", "license", "licencj", "anti-virus", "antywirus", "servers", "serwer", "hardware", "sprzęt", "dostawa sprzętu"],
                    help="drop notices whose title contains any of these words (lowercase); pass --exclude with nothing to keep all")
    ap.add_argument("--max-pages", type=int, default=3)
    ap.add_argument("--csv")
    ap.add_argument("--print-js", action="store_true")
    ap.add_argument("--print-query", action="store_true")
    a = ap.parse_args()
    cpv = a.cpv + (INDUSTRIES[a.industry] if a.industry else [])
    if not cpv:
        ap.error("give --cpv codes or an --industry preset")
    query = build_query(cpv, [c.upper() for c in a.countries], a.days)
    if a.print_query:
        print(json.dumps(body(query, 1), indent=2))
        return
    if a.print_js:
        print(JS.format(query=json.dumps(query), api=API, fields=json.dumps(FIELDS)))
        return
    try:
        total, notices = search(query, a.max_pages)
    except Exception as e:  # network blocked, proxy, API change
        sys.exit(f"TED API not reachable from here ({e}). Run with --print-js and paste it into a browser tab on ted.europa.eu.")
    data = [r for r in rows(notices) if not any(w in r["title"].lower() for w in a.exclude)]
    data.sort(key=lambda r: r["deadline"])
    if a.csv:
        with open(a.csv, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(data[0].keys()) if data else ["id"])
            w.writeheader()
            w.writerows(data)
    print(f"{total} matching notices, {len(data)} after excluding {a.exclude}, searched {dt.date.today()}")
    for r in data:
        val = f"{r['value']} {r['currency']}".strip() or "not stated"
        print(f"{r['deadline']} | {r['country']} | {r['title'][:90]} | {r['buyer'][:40]} | {val} | {r['link']}")


if __name__ == "__main__":
    main()
