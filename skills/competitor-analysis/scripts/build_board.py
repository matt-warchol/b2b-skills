#!/usr/bin/env python3
"""Turn competitor facts (JSON) into one self-contained HTML board.

    python3 scripts/build_board.py facts.json board.html

It refuses facts without a source or date, does all the maths (price for your team size,
how much of the job each plan does, price verdict, closest rivals) and prints a summary
you can quote. No packages needed. Format: references/data-format.md
"""
import json
import pathlib
import sys
from datetime import date

MARK = {"yes": 1, "partial": 0.5, "no": 0, "unknown": 0}
TEMPLATE = pathlib.Path(__file__).resolve().parent.parent / "references" / "board-template.html"


def check(d):
    err = []

    def is_date(v, where):
        try:
            if date.fromisoformat(v) > date.today():
                err.append(f"{where}: date {v} is in the future")
        except (TypeError, ValueError):
            err.append(f"{where}: needs a date like 2026-12-16")

    def is_url(v, where):
        if not str(v or "").startswith(("https://", "http://")):
            err.append(f"{where}: needs a source link")

    for k in ("title", "checked", "currency", "team_size", "jobs", "features", "us", "rivals"):
        if k not in d:
            err.append(f"missing field: {k}")
    if err:
        return err
    is_date(d["checked"], "checked")
    if not 3 <= len(d["jobs"]) <= 5:
        err.append("jobs: name 3 to 5 steps of the buyer's job")
    keys = {f["key"] for f in d["features"]}
    for c in [d["us"], *d["rivals"]]:
        n = c.get("name", "?")
        is_url(c.get("source"), f"{n}: source")
        is_date(c.get("checked"), f"{n}: checked")
        if not c.get("plans"):
            err.append(f"{n}: at least one plan (price null when not public)")
        for p in c.get("plans", []):
            w = f"{n} / {p.get('name')}"
            if len(p.get("jobs", [])) != len(d["jobs"]) or any(j not in MARK for j in p.get("jobs", [])):
                err.append(f"{w}: jobs needs {len(d['jobs'])} marks (yes, partial, no, unknown)")
            if p.get("price") is not None:
                if not isinstance(p["price"], (int, float)) or p["price"] < 0:
                    err.append(f"{w}: price must be a number per month, or null")
                if p.get("currency", d["currency"]) != d["currency"] and p.get("currency") not in d.get("rates", {}):
                    err.append(f"{w}: no exchange rate for {p.get('currency')}")
        for k, f in c.get("features", {}).items():
            if k not in keys:
                err.append(f"{n}: unknown feature key {k}")
            elif f.get("mark") not in MARK:
                err.append(f"{n} / {k}: mark must be yes, partial, no or unknown")
            elif f.get("plan") and f["plan"] not in [p["name"] for p in c.get("plans", [])]:
                err.append(f"{n} / {k}: plan {f['plan']} is not in its plans")
    for r in d["rivals"]:
        if r.get("same_buyer") not in MARK:
            err.append(f"{r.get('name')}: same_buyer must be yes, partial, no or unknown")
        if len(r.get("alive", [])) < 2:
            err.append(f"{r.get('name')}: needs two signs it is still active")
        for a in r.get("alive", []):
            is_url(a.get("url"), f"{r.get('name')}: alive")
    return err


def compute(d):
    size = d["team_size"]
    cur = d["currency"]

    def prepare(c):
        for p in c["plans"]:
            p["depth"] = sum(MARK[j] for j in p["jobs"])
            raw = p.get("price")
            p["cost"] = None
            if raw is not None:
                rate = 1 if p.get("currency", cur) == cur else d["rates"][p["currency"]]
                # A per-user price is multiplied by the team; a plan with too few seats does not fit at all.
                fits = p.get("per") == "user" or p.get("max_users") is None or p["max_users"] >= size
                if fits:
                    p["cost"] = round(raw * rate * (size if p.get("per") == "user" else 1))
        paid = [p for p in c["plans"] if p["cost"]]
        c["entry"] = min((p["cost"] for p in paid), default=None)
        c["depth"] = max(p["depth"] for p in c["plans"])
        return c

    us = prepare(d["us"])
    rivals = [prepare(r) for r in d["rivals"]]
    top = len(d["jobs"])
    ours = max(us["plans"], key=lambda p: p["depth"])
    target = sum(MARK[j] for j in ours["jobs"]) or 1
    for r in rivals:
        best = [max(MARK[p["jobs"][i]] for p in r["plans"]) for i in range(top)]
        shared = sum(min(b, MARK[j]) for b, j in zip(best, ours["jobs"])) / target
        r["close"] = round(50 * MARK[r["same_buyer"]] + 50 * shared)
        fr, fu = r.get("features", {}), us.get("features", {})
        mark = lambda f, k: f.get(k, {}).get("mark", "unknown")
        # "unknown" never becomes a win for us.
        r["we_only"] = [f["label"] for f in d["features"] if mark(fu, f["key"]) == "yes" and mark(fr, f["key"]) == "no"]
        r["they_only"] = [f["label"] for f in d["features"] if mark(fr, f["key"]) == "yes" and mark(fu, f["key"]) == "no"]
    rivals.sort(key=lambda r: (-r["close"], r["name"]))

    offers = [(p["cost"], p["depth"], r["name"], p["name"]) for r in rivals for p in r["plans"] if p["cost"]]
    sign = {"EUR": "€", "USD": "$", "GBP": "£"}.get(cur, cur + " ")
    money = lambda n: f"{sign}{n:,}"
    verdicts = []
    for p in us["plans"]:
        if not p["cost"]:
            continue
        match = sorted(o for o in offers if o[1] >= p["depth"])
        cheaper = [o for o in match if o[0] < p["cost"]]
        near = sorted(o for o in offers if o[0] < p["cost"] and p["depth"] - 0.5 <= o[1] < p["depth"])
        firms = list(dict.fromkeys(o[2] for o in cheaper))
        close_by = list(dict.fromkeys(o[2] for o in near))
        show = lambda o: f"{o[2]} {o[3]} at {money(o[0])}"
        if not offers:
            v, t = "No prices", "No rival shows a price that fits this team, so there is nothing to compare with."
        elif len(firms) >= 2:
            v, t = "At risk", f"{len(firms)} rivals do as much for less, starting with {show(cheaper[0])}."
        elif firms:
            v, t = "Needs proof", f"{show(cheaper[0])} does as much for less. Show why yours is worth more."
        elif close_by:
            v, t = "Needs proof", f"Nothing cheaper does as much, but {show(near[0])} comes within half a step."
        else:
            v, t = "Holds", "No plan with a public price does as much for less."
        rest = [o for o in match if o not in cheaper]
        if rest:
            t += f" The next one that matches it: {show(rest[0])}."
        verdicts.append({"plan": p["name"], "cost": p["cost"], "depth": p["depth"], "verdict": v, "text": t})

    entry = sorted(r["entry"] for r in rivals if r["entry"])
    n = len(entry)
    median = None if not n else entry[n // 2] if n % 2 else round((entry[n // 2 - 1] + entry[n // 2]) / 2)
    hidden = [r["name"] for r in rivals if r["entry"] is None]

    ideas = []
    for f in d["features"]:
        m = us.get("features", {}).get(f["key"], {}).get("mark", "unknown")
        if m not in ("no", "partial"):
            continue
        have = [(next((p for p in r["plans"] if p["name"] == x.get("plan")), None), r, x)
                for r in rivals for x in [r.get("features", {}).get(f["key"], {})] if x.get("mark") == "yes"]
        if not have:
            continue
        priced = sorted(((0 if p["price"] == 0 else p["cost"], r, x) for p, r, x in have if p and (p["cost"] or p["price"] == 0)), key=lambda z: z[0])
        cheapest = priced[0] if priced else None
        where = next((p["name"] for p in sorted((q for q in us["plans"] if q["cost"]), key=lambda q: q["cost"])
                      if cheapest and cheapest[0] <= p["cost"]), None)
        ideas.append({"what": f["label"], "ours": m, "rivals": len(have),
                      "cheapest": f"{cheapest[1]['name']} {cheapest[2]['plan']}, {'free' if cheapest[0] == 0 else money(cheapest[0])}" if cheapest else "only on plans without a public price",
                      "words": next((x["words"] for _, _, x in sorted(have, key=lambda z: -z[1]["close"]) if x.get("words")), ""),
                      "put_in": where or "Top plan"})
    ideas.sort(key=lambda i: (-i["rivals"], i["ours"] != "no"))

    d.update(us=us, rivals=rivals, verdicts=verdicts, ideas=ideas, median=median, hidden=hidden)
    return d


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    d = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
    err = check(d)
    if err:
        sys.exit("Fix these facts first:\n- " + "\n- ".join(err))
    d = compute(d)
    # "<" is escaped so text from a website can never close the script tag.
    data = json.dumps(d, ensure_ascii=False).replace("<", "\\u003c")
    html = TEMPLATE.read_text(encoding="utf-8").replace("/*DATA*/null", data)
    pathlib.Path(sys.argv[2]).write_text(html, encoding="utf-8")
    print(f"Board: {sys.argv[2]}")
    print(f"Median entry price for {d['team_size']} people: {d['currency']} {d['median']}. No public price: {', '.join(d['hidden']) or 'none'}")
    for v in d["verdicts"]:
        print(f"{v['plan']} ({d['currency']} {v['cost']}, {v['depth']:g} of {len(d['jobs'])}): {v['verdict']}. {v['text']}")
    for r in d["rivals"]:
        print(f"{r['close']:>3}  {r['name']}: we only {r['we_only'] or '-'}; they only {r['they_only'] or '-'}")
    for i in d["ideas"]:
        print(f"idea: {i['what']} ({i['ours']}), {i['rivals']} rivals, cheapest {i['cheapest']} -> {i['put_in']}")


if __name__ == "__main__":
    main()
