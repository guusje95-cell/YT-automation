# Customer acquisition plan — Boekfris

Principle: answer real questions zzp'ers search for, for free, and offer the paid file as the logical next step.
No paid ads (€0 budget), no spam, no fake accounts, no fake reviews.

| # | Channel | Status | Automation |
|---|---|---|---|
| 1 | **SEO: free calculators** (belasting reserveren, urencriterium, uurtarief, btw) | Built and tested | Weekly tax-figure check keeps them correct; sitemap auto-generated |
| 2 | **SEO: helpful articles** (2027 changes, % to reserve, urencriterium) | 3 written, sourced | New articles drafted from Search Console queries (needs GSC access) |
| 3 | **Free Lite version** on Gumroad (lead magnet; buyers can opt in to updates) | File and copy ready | Gumroad workflow emails (sales/emails.md) |
| 4 | **Gumroad Discover** (marketplace search) | Tags and copy ready | Passive; 30% fee on those sales |
| 5 | **Google Search Console + Bing Webmaster** (submit sitemap) | Needs owner's Google account | — |
| 6 | **Annual edition** (Boekfris 2028, Dec 2027) to opted-in buyers | Generator is parameterised by year | Rebuild = update params.json + `build_workbook.py --all` |

## Content roadmap (by expected impact)
1. "Btw-aangifte doen als zzp'er: welke rubriek is wat" (pairs with the Btw tab)
2. "KOR 2027: wanneer loont de kleineondernemersregeling" (+ KOR calculator)
3. "Voorlopige aanslag aanvragen als zzp'er" (pairs with the reserve calculator)
4. "Factuur eisen 2027: wat moet erop staan" (+ link to the Lite invoice)
5. "Kilometeradministratie bijhouden" (Kilometers tab)
Each article must answer a real question completely with sourced facts. No mass-generated pages.

## Possible next experiments (only after the first data)
- Affiliate links to bookkeeping software for readers who outgrow Excel (needs program approval).
- English edition for expat freelancers in NL ("Dutch freelancer tax spreadsheet"): same engine, translated.
- Belgian edition: different tax rules, so a separate params file.
