# Backlog: what the weekly factory (W1) builds next

Rules: item 0 always comes first when it applies. One item per run, finished end to end (built → tested → images → listing texts → `publish_queue.md` → pushed).
Every product must answer a real search and must be correct: tax figures come only from `params.json`, verified on official pages.
No filler products and no duplicate listings of the same thing.
Claims: never promise "you no longer need an accountant". Say what it does ("enough for most simple zzp situations: no staff, no bv, no stock") and name the limits.

| Prio | Item | Why now | Price | Status |
|---|---|---|---|---|
| 0 | **Update channel:** when the URLs of Gumroad products 7–9 arrive and the repo is private: write them to `sales/etsy/update_links.json`, run `make_update_pdfs.mjs`, remove both entries from `.gitignore`, commit, and tell the owner that Cowork part B can start and queue "add the PDF to the Etsy listings". Every release: bump the version, update `site/src/update.html` (changelog), queue "replace files + send update e-mail" | Buyers must always be able to get the newest version, Etsy included | — | waiting for URLs |
| 1 | **IB-aangifte invulhulp 2026** (NL) — from your 2026 bookkeeping to the amounts per section of the 2026 income-tax return (winst, ondernemersaftrek, MKB, investeringen), with checks | Filing season Feb–1 May 2027 | €19 | done 2026-12-08 (queued) |
| 2 | **"Wat moet ik nu doen?" panel** on the Dashboard of every edition (free update for buyers): next VAT deadline and the amounts to enter, overdue invoices with the reminder button, what to set aside this month, missing receipts, hours criterion status | Ease of use is the main selling point: the user should never have to think about what is due | update | todo |
| 3 | **Bank import** (free update): paste the CSV export of ING / Rabobank / ABN AMRO / bunq / Knab, and income and expenses are pre-sorted into categories with keyword rules the user can extend. Verify each bank's current export format. | Typing everything in by hand is the biggest gap against bookkeeping apps | update | todo |
| 4 | Same as 1, **English** ("Dutch income tax return helper for freelancers") | Expats look for exactly this | €19 | todo |
| 5 | **Mini templates** from the engine (NL + EN each): btw-aangifte per kwartaal (€12) · kostenregistratie/bonnetjes (€7) · kilometerregistratie (€7) · afschrijving & KIA (€9) · betalingsherinnering/aanmaning (€7) | Each targets its own search term on Etsy, and each points to the full edition | €7–12 | todo |
| 6 | **Starterspakket** bundle (Administratie + Cashflow + IB-hulp) | Higher order value | €49 | after 1–2 |
| 7 | **Branche-editie zorg** (btw-vrijgesteld, BIG/AGB fields) | Large zzp group with specific VAT rules | €29 | todo |
| 8 | **Branche-editie bouw** (verlegde btw, G-rekening note) | Same | €29 | todo |
| 9 | **Offerte + projecturen** | Natural extension | €12 | todo |
| 10 | **Huishoudboekje / privé-budget** (NL) | Very high search volume; check the competition first | €7 | research |

Content (one article in each run that has time left; real questions only, with sources):
**Moneybird free plan stopped: alternatives without a subscription** (factual comparison; highest priority, timely) · aangifte IB zzp 2026 stap voor stap · btw-aangifte rubrieken uitgelegd · voorlopige aanslag zzp · KIA 2027 ·
EN: how to file a Dutch VAT return as a freelancer · Dutch income tax return for freelancers · zelfstandigenaftrek explained.

Marketing tasks (see strategy/marketing.md): FAQPage structured data on tools and articles (quick win) · E-book funnel "Zzp-administratie & belasting 2027" for KDP + Kobo, written from our verified articles, with AI disclosure (after the first sales; the owner sets up the accounts) · Gumroad e-mail flow "VAT deadline reminder" for Lite users (opt-in), one per quarter · Pinterest pin images (1000×1500) for each product and tool, once the owner has a Pinterest business account.

## New markets (Motor E): same engine, other buyers
Rule: validate before building. A run that picks one of these first checks three things: (1) Etsy and Google show buyers searching for it, (2) there is room against the competition, (3) local rules matter, so that our strength (correct local figures, tested every week) counts. If a check fails, mark the item `rejected` with the reason.

| Prio | Market | First signal (2026-12-07) | Status |
|---|---|---|---|
| E1b | **Penningmeester-pakket** for NL associations and foundations (kasboek, begroting, contributie-administratie, annual report for the kascommissie) | Searching found no specific association template, only generic cash books; every association has a treasurer who changes every few years | research |
| E2 | **Germany: Freiberufler/Kleinunternehmer** (EÜR + Umsatzsteuer, §19 UStG) | Several EÜR templates on Etsy.de, so demand exists; the market is much larger than NL; this needs German parameters checked against official sources | research |
| E3 | **Belgium: zelfstandigen (hoofd- en bijberoep)**: social contributions 20.5%, exemption threshold for bijberoep, quarterly provisional contributions, management fee, plus Belgian VAT and personal income tax basics. Every figure must come from official Belgian sources (socialsecurity.be, financien.belgium.be) and go into params with a weekly check | Scout 2026-12: highest score; same language, no specific template found | **next after bank import** |
| E4 | VvE-administratie (small owners' associations) | Excel is in use, but there are reports that it is error-prone | later |
| — | Huishoudboekje | Free versions exist from banks (e.g. Rabobank) and Nibud, so the gap is small | deprioritized |

## Approval-dependent income layers (see strategy/scout/2026-12-kansen.md)
- **Affiliate layer (B) — APPROVED to prepare (owner, 2026-12-07); owner still signs up at Daisycon:** after sign-up, build an honest page "Excel of boekhoudapp?" plus tool pages with clearly labelled affiliate links (Jortt, Moneybird, insurance). Always disclosed; no ranking changes for money.

- **Pricing test (from `strategy/scout/2026-12-concurrentie.md`):** Etsy competitors sell at €9–15. Prepare an Etsy entry listing at €12–15 and review the prices after 30 days of data. Cowork task: collect competitor shop data (sales count, review count, "On Etsy since").
