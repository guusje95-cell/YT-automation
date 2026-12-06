# Operations — what runs automatically

| Task | How | Owner involvement |
|---|---|---|
| Product tests | GitHub Actions on every push: builds all 4 workbooks, recalculates in LibreOffice, checks for 0 formula errors, compares totals/VAT/tax against an independent Python model | none |
| Site tests | Same workflow: builds the site, crawls every page and asset, checks calculator results against the Python model, mobile overflow | none |
| Deploy | Cloudflare Pages rebuilds the site on every push | none after setup |
| Tax figures correct? | Weekly (Mon): `params_check.py` checks every IB/korting figure against belastingdienst.nl; on a mismatch the run fails and GitHub emails the owner | when it fails: tell Claude "update the tax figures" |
| Sales report | Weekly (Mon): `report.py` pulls Gumroad sales → `ops/dashboard.md` + `ops/reports/` (revenue, refunds, fees, costs, net profit, customers, Lite→paid, products, referrers, milestones) | read it (2 min) |
| Checkout, delivery, VAT, receipts | Gumroad | none |
| Buyer onboarding emails | Gumroad workflows (`sales/emails.md`) | none after setup |
| Support | Replies drafted from `sales/support_macros.md`; refunds are one click in Gumroad | ~5 min/month (Est) |
| Annual edition | Update `product/params.json` → `python build_workbook.py --all` → upload | Dec: upload the file (5 min) |

Metrics with no connected source (website visitors, traffic sources, conversion rate) are shown as **unavailable**
until the Cloudflare Web Analytics API token is connected. They are never estimated in the dashboard.

Local commands:
```bash
cd business/boekfris/product && python build_workbook.py --all && python test_workbook.py
cd ../site && python build.py && node test_site.mjs ref.json       # ref.json: see .github/workflows/boekfris.yml
cd ../ops && GUMROAD_ACCESS_TOKEN=... python report.py ; python params_check.py
```
