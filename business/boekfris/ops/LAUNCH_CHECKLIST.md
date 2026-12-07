# Launch checklist — the only steps that need the owner (≈45 minutes, once)

> Faster: do only the identity/payout steps yourself (legal, Gumroad sign-up + payouts, Cloudflare sign-up), then paste `ops/COWORK_OPDRACHT.md` into Claude Cowork; it does steps 2–3 for you.

Everything else is built and tested. These steps involve accounts, identity, payouts or legal registration,
which I am not allowed to do for you. After step 3, send me the values in **bold** and I finish the rest.

## 0. Make the repository private (1 min) — required
The repository `guusje95-cell/YT-automation` is **public**, so anyone can download the paid .xlsx files and read the sales reports there.
GitHub → the repository → Settings → General → Danger Zone → Change visibility → **Private** (free). Cloudflare Pages and Cowork keep working.
Note: private repositories get 2,000 free GitHub Actions minutes per month, which is enough for our tests and the weekly job.

## 1. Legal (10 min)
- [ ] Search "Boekfris" in the KVK handelsnamen search (kvk.nl) and at BOIP (boip.int). If it's taken, tell me and I rebrand (one config change plus a logo tweak).
- [ ] Register "Boekfris" as a trade name of your existing eenmanszaak, or register an eenmanszaak. Check with your adviser how Gumroad payouts go in your VAT return (`strategy/legal_tax_nl.md`).

## 2. Gumroad, the shop: payment, delivery, VAT, receipts (20 min)
- [ ] Create a free account at gumroad.com (username e.g. `boekfris`). Set up payouts to your bank account yourself; I must not do this.
- [ ] New product → Digital product → follow `sales/gumroad_listing.md` **Product 1** (upload the 2 .xlsx files from `product/dist/`, cover image and thumbnail from `sales/`).
- [ ] Same for **Product 2 (Lite)**, price €0+.
- [ ] Products 3–6 (Cashflowplanner €19, Bundel €39, English €29, English Lite €0+): same routine, copy in the same file. About 3 minutes each.
- [ ] **Check the VAT display:** open your product page in a private window as an NL visitor. If checkout shows €29 + VAT, set the price to €23.97 so the total is €29.00.
- [ ] Emails → Workflows: paste the texts from `sales/emails.md` (optional but recommended).
- [ ] Settings → Advanced → create an application and copy its **access token** (for the automatic weekly report). Do not paste it in chat: add it in GitHub → repo Settings → Secrets → Actions as `GUMROAD_ACCESS_TOKEN`.

## 3. Website hosting, free (10 min)
- [ ] Create a free Cloudflare account → Workers & Pages → Create → Pages → Connect to Git → this repository.
  - Production branch: `claude/ai-entrepreneur-business-hbedva` (every push I make then goes live automatically)
  - Build command: `python3 business/boekfris/site/build.py --production`
  - Build output directory: `business/boekfris/site/dist`
  - Project name: `boekfris` (→ https://boekfris.pages.dev)
- [ ] In the Pages project: Metrics → enable Web Analytics (free, cookieless).
- [ ] Send me: **Gumroad product URLs (6)**, **support email address** (a free mailbox you forward to yourself, or your existing one), **name / city / KVK number** for the legal pages. I'll fill in `site/config.json`; the production build refuses to run until these are set.

## 4. Search engines (5 min)
- [ ] Google Search Console → add property `https://boekfris.pages.dev/` → choose "HTML file" verification → send me the file name; I add it to the site. Then submit `sitemap.xml`.

## 5. Etsy (approved by the owner on 2026-12-07)
- [ ] Open an Etsy seller account yourself: shop name `Boekfris`, identity, payout bank account, payment card for fees. Any one-time opening fee is yours to pay; Etsy shows it during set-up.
- [ ] Paste **Deel B** of `ops/COWORK_OPDRACHT.md` into Cowork: it creates the 4 listings from `sales/etsy/listings.md` (≈ $0.80 listing fees per 4 months).
- [ ] Etsy fees (help.etsy.com, Dec 2026): $0.20 per listing (and renewal), 6.5% transaction fee, NL payment processing 4% + €0.30. Optional Offsite Ads 15%, only on sales those ads bring in. Etsy collects the EU VAT on digital items from buyers.

## Not needed / explicitly not done
- No domain purchase (boekfris.pages.dev is free; `boekfris.nl` would cost ~€10/yr and needs your approval).
- No paid tools, ads or trials.
