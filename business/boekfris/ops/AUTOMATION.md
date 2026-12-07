# Automation: how Boekfris runs by itself (€0 per month)

No n8n or Zapier is needed. n8n Cloud costs a monthly fee, and self-hosting needs a paid server; neither is
approved and neither adds anything we need. Everything below runs on free tiers or on tools the owner already has.

| # | Workflow | Runs on | When | What it does | Owner time |
|---|---|---|---|---|---|
| W1 | **Product factory + content** | Claude scheduled task (cloud, this repo) | weekly, Tuesday | Builds the next item from `ops/backlog.md` (a product, translation or article), runs all tests, renders images and listing texts, adds it to `ops/publish_queue.md`, pushes. | 0 |
| W2 | **Website deploy** | Cloudflare Pages (free) | every push | Builds and publishes the site. The production build refuses while placeholders remain. | 0 |
| W3 | **Tax-figure check + sales report** | GitHub Actions (free) | Monday | Checks all 38 tax figures against belastingdienst.nl and rijksoverheid.nl, and pulls the Gumroad sales report. Fails loudly when something changed. | 0 |
| W4 | **Publisher** | Claude Cowork scheduled task (owner's computer, browser) | weekly, Wednesday | Reads `ops/publish_queue.md` and creates the new Gumroad products and Etsy listings exactly as written. Reports the links back; W1 picks them up. | computer on |
| W5 | **Checkout, delivery, VAT, receipts, buyer e-mails** | Gumroad / Etsy (built in) | every sale | Payment, file delivery, EU VAT, receipt, follow-up e-mail flow. | 0 |
| W6 | **Monthly review** | Claude (in W1, first run of the month) | monthly | Reads the sales report and decides what to build, drop or reprice. Sends the owner one short report. | read 5 min |
| — | Refunds and support questions | Gumroad / Etsy inbox | rare | The answers are prepared in `sales/support_macros.md`; Cowork can draft replies, and the owner clicks send. | ~5 min/month |

**What stays with the owner:** identity, payouts, taxes, and approval for anything that costs money (paid ads, a domain)
or that goes out in the owner's name (B2B e-mails).

**Why there is a separate publisher (W4):** Gumroad's API cannot create products. Etsy's API can, but it needs an
approved developer app and OAuth tokens that expire every 90 days. A Cowork task in the logged-in browser is simpler,
free and auditable. If volume grows, an approved Etsy API app can replace W4.

## Notifications: how the owner hears what happens

| Event | Channel | Setup needed |
|---|---|---|
| A sale | Gumroad e-mail "You made a sale" and Etsy e-mail; push notifications in the Gumroad app and the Etsy Seller app | install the apps, turn on notifications |
| The weekly factory finished (Tuesday) | **GitHub issue "Boekfris fabriek <date>"** mentioning the owner: e-mail plus a push in the GitHub mobile app. Also a message in this Claude conversation. | GitHub app with notifications on |
| The weekly report and tax-figure check (Monday) | **GitHub issue "Boekfris weekrapport <date>"**, marked "Actie nodig" when a figure changed | the workflow must be on the default branch (see below) |
| A test or build failed | GitHub e-mail about the failed workflow run | none (GitHub default) |
| New items published (Wednesday) | Cowork's report in the Claude desktop app | none |
| A customer question or refund request | Gumroad and Etsy inbox, plus e-mail | none |

**Default-branch note:** GitHub runs scheduled workflows only from the repository's default branch (`main`). All work
lives on `claude/ai-entrepreneur-business-hbedva`, so the Monday schedule starts only after this branch is merged into
`main`; manual runs work already. Until then the Tuesday factory run (W1) also runs the tax-figure check, so nothing is missed.
