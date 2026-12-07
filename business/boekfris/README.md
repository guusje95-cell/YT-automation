# Boekfris — zzp-administratie in Excel

An AI-operated digital-product business for freelancers (zzp'ers) in the Netherlands, sold once (no subscription)
through Gumroad, which is merchant of record. Product line: Lite (free), Zzp-administratie 2027 (€29), Cashflowplanner
(€19), Bundel (€39), English edition (€29 + free Lite). Free calculators on boekfris.pages.dev bring in buyers.
Growth plan (Dutch): `strategy/groeiplan.md`.

**Status:** built and tested; launch waits on the owner's account steps → `ops/LAUNCH_CHECKLIST.md`.

| Folder | Contents |
|---|---|
| `strategy/` | 20-opportunity scoring + decision, financial model, acquisition plan, NL legal/tax notes |
| `product/` | `params.json` (tax figures, single source of truth), `build_workbook.py`, `tax_reference.py`, `test_workbook.py`, `dist/` (the sellable files) |
| `site/` | static site generator (`build.py`), page sources (`src/`), assets, calculators (`assets/calc.js`), browser tests |
| `sales/` | Gumroad listing copy, cover images, buyer emails, support macros |
| `ops/` | launch checklist, sales dashboard script, tax-figure monitor, costs, execution log |
