# Publish queue: read by the Cowork publisher (W4)

Cowork: handle every item with status `ready`, in order. For each item, create the product (Gumroad) and/or the listing (Etsy)
exactly as written in the referenced listing file, with the files and images it names. Then report back the links
(the owner pastes them to Claude, who sets the status to `live` and records the links).
Rules: pay nothing beyond Etsy's normal $0.20 listing fee, enter no bank details, put no secrets in chat, and copy the texts verbatim.

| Item | Gumroad | Etsy | Listing file | Status |
|---|---|---|---|---|
| Administratie 2027, Lite, Cashflow, Bundel, EN, EN Lite | 6 products | — | `sales/gumroad_listing.md` | ready (launch, Cowork part A) |
| Administratie 2027, Cashflow, Bundel, EN | — | 4 listings | `sales/etsy/listings.md` | ready (launch, Cowork part B) |
| Update channels 7–9 (unlisted, €0) | 3 products | — | `sales/gumroad_listing.md` (Products 7–9) | ready |
| IB-aangifte invulhulp 2026 | Product 10 (`ib-2026`, €19) | Listing 5 (€19) | `sales/gumroad_listing.md` (Product 10) + `sales/etsy/listings.md` (5) | ready (after launch A/B) |
