# Boekfris — business selection (Phase 1–2)

_Date: 2026-12-06. Labels: **Fact** (sourced/tested), **Est** (estimate), **Judgment** (my scoring)._

## 1. Twenty opportunities, weighted

Weights: zero upfront cost ×3, automation ×3 (critical); margin, demand, time-to-first-revenue ×2.5 (very high);
competition, scalability, acquisition difficulty, operational complexity, legal/platform risk ×2 (high).
For the last four, a **high score = favourable** (low competition, easy acquisition, simple, low risk).
Scores are **Judgment**, informed by the research below; recompute with `python score_opportunities.py`.

| # | Opportunity | zero_cost | automation | margin | demand | time_to_rev | competition | scalability | cac | complexity | legal | **Weighted** |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | NL zzp-administratie spreadsheet (Gumroad, MoR) + free calculator site | 10 | 8 | 9 | 7 | 8 | 6 | 7 | 6 | 8 | 8 | **7.83** |
| 2 | English budget/finance spreadsheet templates (Etsy/Gumroad) | 8 | 8 | 9 | 8 | 7 | 2 | 7 | 4 | 8 | 8 | **7.06** |
| 3 | Notion templates (productivity/finance) | 9 | 8 | 9 | 6 | 6 | 2 | 7 | 4 | 7 | 8 | **6.79** |
| 4 | Figma/Canva design kits | 9 | 8 | 9 | 6 | 5 | 2 | 7 | 4 | 7 | 8 | **6.68** |
| 5 | Affiliate SEO site (bookkeeping software NL) | 9 | 8 | 9 | 6 | 2 | 4 | 7 | 4 | 7 | 7 | **6.45** |
| 6 | Programmatic SEO data site (ads revenue) | 9 | 9 | 9 | 5 | 2 | 4 | 8 | 4 | 6 | 6 | **6.38** |
| 7 | Faceless YouTube channel (existing Parsec Notes pipeline) | 10 | 7 | 8 | 7 | 2 | 4 | 8 | 5 | 4 | 6 | **6.28** |
| 8 | Automated competitor-monitoring reports (B2B subscription) | 8 | 8 | 8 | 5 | 4 | 6 | 7 | 3 | 5 | 7 | **6.23** |
| 9 | Micro-SaaS for NL webshops (overlaps owner's Retourwinst) | 7 | 8 | 9 | 6 | 3 | 6 | 9 | 4 | 3 | 6 | **6.21** |
| 10 | Online course (no face; slides + TTS) | 9 | 6 | 9 | 6 | 4 | 3 | 7 | 3 | 5 | 7 | **6.06** |
| 11 | Stock photos / AI art on marketplaces | 9 | 8 | 9 | 5 | 4 | 1 | 6 | 3 | 8 | 5 | **6.04** |
| 12 | Paid newsletter (niche data) | 9 | 7 | 9 | 5 | 2 | 4 | 7 | 3 | 6 | 7 | **6.04** |
| 13 | AI-written e-books on Amazon KDP | 9 | 8 | 7 | 5 | 6 | 2 | 6 | 4 | 7 | 4 | **6.04** |
| 14 | Chrome extension with freemium | 8 | 7 | 8 | 5 | 3 | 4 | 8 | 4 | 4 | 6 | **5.83** |
| 15 | WordPress/Shopify themes or plugins | 8 | 6 | 9 | 6 | 3 | 2 | 8 | 4 | 3 | 7 | **5.74** |
| 16 | B2B lead lists from public data | 8 | 7 | 8 | 6 | 5 | 4 | 6 | 3 | 5 | 3 | **5.72** |
| 17 | Micro-SaaS: AI invoice/receipt extractor (needs API spend) | 4 | 9 | 7 | 6 | 3 | 3 | 9 | 4 | 3 | 5 | **5.40** |
| 18 | Print-on-demand apparel/mugs | 7 | 6 | 4 | 7 | 5 | 2 | 6 | 3 | 6 | 6 | **5.32** |
| 19 | Dropshipping store | 3 | 5 | 3 | 7 | 4 | 2 | 6 | 2 | 3 | 4 | **3.96** |
| 20 | Marketplace arbitrage / reselling | 2 | 3 | 4 | 7 | 6 | 3 | 4 | 4 | 2 | 4 | **3.89** |

## 2. Top five, examined

| Option | Evidence | Verdict |
|---|---|---|
| **NL zzp-administratie spreadsheet** | **Fact:** 1.1M zzp'ers with self-employment as main job (CBS, Q3 2026) and 1.8M zzp registrations at KVK (30-06-2026). Free templates exist (Onderneming.nl, Rompslomp, Knab) but they each cover one task. Paid Excel packages sell for ~€25–37 (e.g. "Boekhouden in Excel"). Accounting SaaS costs a monthly fee. **Fact:** the 2027 rules change (zelfstandigenaftrek €900, startersaftrek €10, new brackets), so every zzp'er needs updated numbers, and that recurs every year. | **Chosen.** A Dutch-language niche that large template sellers ignore. Yearly editions give repeat revenue. No inventory, €0 cost, fully digital delivery. |
| English budget spreadsheets | High search interest ("google sheets templates" ~18k/mo, "budget spreadsheet" ~10k/mo, per a vendor blog, so weak evidence). Extremely saturated on Etsy, and Etsy charges listing fees (not €0). | Backup: the same build pipeline can produce English editions later. |
| Notion templates | Demand is real but the market is crowded and there are signals it is cooling. Building in Notion needs the owner's workspace/API. | Rejected for now. |
| Figma/Canva kits | Saturated, and the work is design-heavy with weaker differentiation. | Rejected. |
| Affiliate SEO (NL bookkeeping software) | Slow (6–12 months of SEO) and needs affiliate-program approval. | **Merged in:** the Boekfris site's calculator/content pages can carry affiliate links later at no extra cost. |

The existing **Parsec Notes YouTube business** (in this repo) scores high on automation but low on time-to-revenue
(YPP thresholds before any ad income), and it is blocked on the owner's channel setup. It stays parked. It is not
abandoned: it complements Boekfris, but it is not the fastest path to a first euro.

Not chosen, on principle: dropshipping/arbitrage (needs capital, high risk); a micro-SaaS for webshops (overlaps
the owner's existing Retourwinst business); AI e-books (low quality bar, platform risk).

## 3. Why Boekfris wins
1. **€0 to start, verified:** Gumroad has no monthly fee and charges 10% + $0.50 per direct sale (30% on Discover).
   It is the merchant of record and collects and remits EU VAT (Gumroad help centre). Hosting on Cloudflare Pages
   and its analytics are free.
2. **The product is fully buildable and testable here:** the workbook is generated by code, recalculated in
   LibreOffice, and verified against an independent Python model (all tests pass).
3. **Timely:** the 2027 tax changes give a reason to buy now, and a reason to buy again every December.
4. **Acquisition without ads:** high-intent Dutch searches ("hoeveel belasting reserveren zzp", "urencriterium",
   "uurtarief berekenen") are answered by free calculators that link to the product. The free Lite version
   captures buyers. Gumroad Discover is a second channel.
5. **Low risk:** clear disclaimers, no advice claims, tax figures sourced and auto-checked weekly against
   belastingdienst.nl.

## 4. Design (Phase 2)
- **Customer:** Dutch sole traders (eenmanszaak/zzp) without staff, who invoice services, have 1–20 clients,
  prefer no subscription, and are comfortable in Excel/Google Sheets.
- **Product:** "Boekfris 2027" workbook: invoices, hours plus the 1,225-hour tracker, costs, mileage, VAT return per
  quarter by rubriek, tax reserve (IB + Zvw), dashboard. Plus "Boekfris Lite" (free): invoices and hours.
- **Price:** €29 once (anchored between the free templates and €25–37 paid Excel packages; one month of a
  typical bookkeeping subscription). 14-day refund.
- **Revenue model:** one-off sales, an annual edition (Boekfris 2028 in Dec 2027), and later possibly
  English/BE editions, affiliate links on calculator pages, and add-on templates (offerte, jaarrekening-overzicht).
- **Brand:** Boekfris ("boek" + "fris": fresh, tidy books). Teal #0F766E, mint #CCFBF1, amber #F59E0B,
  system UI font. Tone: plain, honest, Dutch "je". The name had no web hits on 2026-12-06; owner still has to check
  the KVK handelsnamen and BOIP registers (both free).
- **Tech:** Python generator → .xlsx; static site generator → Cloudflare Pages; Gumroad for checkout,
  delivery, receipts, refunds, VAT and buyer emails; GitHub Actions for tests, the weekly report and the tax check.

## Sources
- CBS, Zzp'ers 2013–2026 (statistische trends 2026); ZZP Nederland on KVK registrations (30-06-2026)
- Belastingdienst: heffingskortingen 2026 (fisin2026); voorlopige aanslag 2027 tarieven en heffingskortingen;
  inkomensafhankelijke bijdrage Zvw 2026; Regeling zorgverzekering 2027 (via taxlive.nl)
- Belastingplan 2027 coverage (rabobank.nl, novak.nl, belastinghelden.nl): zelfstandigenaftrek €900, startersaftrek €10
- Gumroad help centre "Dealing with VAT" and pricing page; checkoutpage.com Gumroad fees 2026
- Payhip VAT page and reviews (alternative platform)
- Mijnzzp, Onderneming.nl, Rompslomp, Knab (competing free templates and positioning)
