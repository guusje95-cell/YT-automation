"""Boekfris business dashboard.

    GUMROAD_ACCESS_TOKEN=... python report.py            # live data -> reports/<date>.md + dashboard.md
    python report.py --fixture fixtures/sample_sales.json # offline test with clearly-labelled MOCK data

Pulls sales from the Gumroad API (GET /v2/sales). Personal data (emails, names) is never written to disk.
Metrics that no connected source provides are printed as "unavailable", never estimated.
Costs: operating costs are read from costs.json (all €0 unless the owner approves spending).
"""
import argparse
import json
import os
import sys
import urllib.parse
import urllib.request
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path

HERE = Path(__file__).parent
USD_EUR = None  # Gumroad reports in the product currency; products are priced in EUR.


def fetch_sales(token, after="2026-01-01"):
    sales, key = [], None
    while True:
        q = {"access_token": token, "after": after}
        if key:
            q["page_key"] = key
        url = "https://api.gumroad.com/v2/sales?" + urllib.parse.urlencode(q)
        with urllib.request.urlopen(url, timeout=30) as r:
            data = json.load(r)
        if not data.get("success"):
            raise SystemExit("Gumroad API error: " + json.dumps(data)[:300])
        sales += data.get("sales", [])
        key = data.get("next_page_key")
        if not key:
            return sales


def clean(s):
    """Keep only non-personal fields."""
    cents = lambda v: (float(v) / 100) if v not in (None, "") else 0.0
    return {
        "date": (s.get("created_at") or "")[:10],
        "product": s.get("product_name") or s.get("product_id"),
        "gross": cents(s.get("price")),
        "fee": cents(s.get("gumroad_fee")),
        "refunded": bool(s.get("refunded")) or bool(s.get("partially_refunded")),
        "referrer": (s.get("referrer") or "direct").split("/")[2] if "://" in (s.get("referrer") or "") else (s.get("referrer") or "direct"),
        "country": s.get("country") or "?",
        "buyer": hash(s.get("email") or s.get("purchase_email") or s.get("id")),  # in-memory only, for repeat-customer count
    }


def build(sales, mock=False):
    costs = json.loads((HERE / "costs.json").read_text())
    today = date.today()
    paid = [s for s in sales if s["gross"] > 0]
    free = [s for s in sales if s["gross"] == 0]
    gross = sum(s["gross"] for s in paid)
    refunds = sum(s["gross"] for s in paid if s["refunded"])
    fees = sum(s["fee"] for s in paid if not s["refunded"])
    opex = sum(c["eur_per_month"] for c in costs["monthly"]) * max(1, len({s["date"][:7] for s in sales}) or 1) + sum(c["eur"] for c in costs["one_off"])
    net = gross - refunds - fees - opex
    buyers = Counter(s["buyer"] for s in paid if not s["refunded"])
    month = defaultdict(lambda: [0, 0.0])
    for s in paid:
        if not s["refunded"]:
            month[s["date"][:7]][0] += 1
            month[s["date"][:7]][1] += s["gross"]
    last30 = [s for s in paid if s["date"] >= (today - timedelta(days=30)).isoformat() and not s["refunded"]]
    conv_lite = (len({s["buyer"] for s in paid} & {s["buyer"] for s in free}) / len({s["buyer"] for s in free})) if free else None
    milestones = [("First paying customer", len(buyers) >= 1), ("€100 revenue", gross - refunds >= 100), ("€500 revenue", gross - refunds >= 500)] + \
                 [(f"€{m:,} in a calendar month", any(v[1] >= m for v in month.values())) for m in (1000, 2500, 5000, 10000)]
    L = []
    L.append(f"# Boekfris dashboard — {today.isoformat()}" + ("  ⚠️ MOCK DATA (fixture), NOT REAL RESULTS" if mock else ""))
    L.append("")
    L.append("| Metric | Value |\n|---|---|")
    rows = [
        ("Revenue (gross, incl. refunded)", f"€ {gross:,.2f}"),
        ("Refunds", f"€ {refunds:,.2f} ({sum(1 for s in paid if s['refunded'])} orders)"),
        ("Platform fees (Gumroad)", f"€ {fees:,.2f}"),
        ("Operating costs (costs.json)", f"€ {opex:,.2f}"),
        ("**Net profit before income tax**", f"**€ {net:,.2f}**"),
        ("Paid orders (excl. refunded)", sum(buyers.values())),
        ("Paying customers", len(buyers)),
        ("Repeat customers", sum(1 for v in buyers.values() if v > 1)),
        ("Free Lite downloads", len(free)),
        ("Lite → paid conversion", f"{conv_lite:.1%}" if conv_lite is not None else "unavailable (no Lite downloads yet)"),
        ("Paid orders, last 30 days", len(last30)),
        ("Gross margin (after fees & refunds)", f"{(gross - refunds - fees) / (gross - refunds):.1%}" if gross - refunds > 0 else "unavailable"),
        ("Customer acquisition cost", "€ 0.00 (no paid acquisition)" if opex == 0 else f"€ {opex / max(1, len(buyers)):,.2f}"),
        ("Website visitors / traffic sources", "unavailable — connect Cloudflare Web Analytics API (see ops/README)"),
        ("Site → checkout conversion rate", "unavailable — needs visitor data"),
    ]
    L += [f"| {a} | {b} |" for a, b in rows]
    L.append("\n## Sales by month\n| Month | Orders | Revenue |\n|---|---|---|")
    L += [f"| {m} | {v[0]} | € {v[1]:,.2f} |" for m, v in sorted(month.items())] or ["| – | 0 | € 0 |"]
    L.append("\n## Products\n| Product | Orders | Revenue |\n|---|---|---|")
    prod = defaultdict(lambda: [0, 0.0])
    for s in sales:
        if not s["refunded"]:
            prod[s["product"]][0] += 1
            prod[s["product"]][1] += s["gross"]
    L += [f"| {p} | {v[0]} | € {v[1]:,.2f} |" for p, v in sorted(prod.items(), key=lambda x: -x[1][1])]
    L.append("\n## Referrers (Gumroad-reported)\n| Source | Orders |\n|---|---|")
    L += [f"| {r} | {n} |" for r, n in Counter(s["referrer"] for s in sales).most_common(10)]
    L.append("\n## Milestones\n" + "\n".join(f"- [{'x' if ok else ' '}] {m}" for m, ok in milestones))
    L.append("\n_Revenue is gross of Gumroad's VAT handling (Gumroad is merchant of record). Income tax not deducted._")
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--fixture")
    a = ap.parse_args()
    if a.fixture:
        raw, mock = json.loads(Path(a.fixture).read_text())["sales"], True
    else:
        token = os.environ.get("GUMROAD_ACCESS_TOKEN")
        if not token:
            sys.exit("Set GUMROAD_ACCESS_TOKEN (Gumroad → Settings → Advanced → Applications → access token). Never commit it.")
        raw, mock = fetch_sales(token), False
    md = build([clean(s) for s in raw], mock)
    out = HERE / "reports" / f"{date.today().isoformat()}{'_MOCK' if mock else ''}.md"
    out.write_text(md)
    if not mock:
        (HERE / "dashboard.md").write_text(md)
    print(md)
    print("written:", out)
