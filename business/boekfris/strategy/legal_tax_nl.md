# Legal & tax notes (Netherlands) — what applies to Boekfris

_This is preparation, not legal or tax advice. Items marked **Owner** need the owner or their adviser._

| Topic | Situation | Action |
|---|---|---|
| Business registration | Selling products for profit is a business activity; income goes in box 1 as winst uit onderneming (or "resultaat overige werkzaamheden" if small and incidental, which the Belastingdienst assesses). | **Owner:** if you already have an eenmanszaak (e.g. for Retourwinst), register "Boekfris" as an extra handelsnaam at KVK; otherwise register an eenmanszaak. Confirm with your adviser. |
| Trade name / trademark | "Boekfris" had no web hits (2026-12-06). | **Owner:** check the KVK handelsnamen search and the BOIP trademark register (both free) before launch. |
| VAT on sales | Gumroad acts as merchant of record for EU/UK buyers and collects and remits the VAT (Gumroad help centre). The owner's supply is then a service to Gumroad (USA). | **Owner/adviser:** confirm how Gumroad payouts go in your VAT return (likely rubriek 1e, a service to a non-EU business), and whether this affects KOR use. |
| Income tax | Profit = payouts minus costs (€0 so far). | Use `ops/dashboard.md` figures for your IB return. |
| Consumer law | Digital content: the legal withdrawal right ends once download starts with the buyer's consent (Gumroad's checkout). We offer a voluntary 14-day refund anyway. Prices are shown incl. VAT. | Verify the Gumroad VAT display (launch checklist). |
| Privacy (AVG/GDPR) | Site: no cookies, cookieless analytics. Gumroad processes buyer data as MoR; we receive name/email for fulfilment. | Privacy statement is on the site. No marketing email without opt-in. |
| Product liability | Clear "estimate, not advice" disclaimers in the product, on the site and in the terms; liability capped at the purchase price (except intent/gross negligence). | Keep tax parameters current (automated weekly check). |
| IP | All code, text and images are created for this project; screenshots are of our own file with fictitious data. No third-party assets. | — |
| Secrets | Gumroad token only in a GitHub Actions secret / environment variable; `.gitignore` covers `.env` and `config/secrets/`. | — |
