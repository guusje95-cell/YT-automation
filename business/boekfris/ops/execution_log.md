# Execution log

## 2026-12-06 — session 1: discover → design → build → test
- Inspected environment: Python 3 + openpyxl, LibreOffice (headless), Node 22 + Playwright/Chromium, web search/fetch; no payment, hosting or marketplace accounts; GitHub access to this repo only.
- Found an existing YouTube business (Parsec Notes) blocked on the owner's channel setup; scored it alongside the other options.
- Researched and scored 20 opportunities (`strategy/decision_report.md`); chose a Dutch zzp-administratie workbook sold via Gumroad (MoR) with free calculators for acquisition.
- Verified tax parameters 2026/2027 directly on belastingdienst.nl (box 1, AHK, arbeidskorting, Zvw) and in Belastingplan 2027 coverage (zelfstandigenaftrek €900, startersaftrek €10, km €0,25).
- Built: workbook generator (full, Lite, demo editions); LibreOffice-based test suite (0 formula errors; totals, VAT rubriek 1a, deadlines and tax reserve match the reference); real screenshots; static website (13 pages: sales page, 4 calculators, 3 articles, legal pages); Playwright tests (all pages and assets 200, 0 console errors, JS = Python on 24 tax cases, no mobile overflow); Gumroad cover images and copy; buyer email workflows; support macros; Gumroad sales report (tested on MOCK fixture only); weekly tax-figure monitor (passes against the live site); GitHub Actions workflow.
- Bugs found and fixed during testing: year-end projection ×12 when the book year hadn't started; "0" shown on invoices for empty settings; mobile nav wrapping; Gumroad cover title overlapping the screenshot.
- Not done (needs the owner): Gumroad account and payouts, Cloudflare Pages connection, KVK trade name, Search Console. See `ops/LAUNCH_CHECKLIST.md`.
- Revenue to date: €0. Costs to date: €0.
