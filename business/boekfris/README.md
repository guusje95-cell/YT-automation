# Boekfris — zzp-administratie in Excel

An AI-operated digital-product business: a Dutch Excel/Google Sheets workbook for freelancers (zzp'ers):
invoices, hours (urencriterium), costs, mileage, VAT return per quarter and the income-tax reserve. Sold once
(€29) through Gumroad, which is merchant of record. Free calculators on boekfris.pages.dev bring in buyers.

**Status:** built and tested; launch waits on the owner's account steps → `ops/LAUNCH_CHECKLIST.md`.

| Folder | Contents |
|---|---|
| `strategy/` | 20-opportunity scoring + decision, financial model, acquisition plan, NL legal/tax notes |
| `product/` | `params.json` (tax figures, single source of truth), `build_workbook.py`, `tax_reference.py`, `test_workbook.py`, `dist/` (the sellable files) |
| `site/` | static site generator (`build.py`), page sources (`src/`), assets, calculators (`assets/calc.js`), browser tests |
| `sales/` | Gumroad listing copy, cover images, buyer emails, support macros |
| `ops/` | launch checklist, sales dashboard script, tax-figure monitor, costs, execution log |
