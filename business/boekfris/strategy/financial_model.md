# Financial model — Boekfris

_All forward-looking numbers are **estimates (Est)**, not results. Actual results are only in `ops/dashboard.md`._

## Unit economics (Est, €29 shown price, Dutch buyer)
| Item | € per sale |
|---|---|
| Price paid by Dutch consumer (incl. 21% btw) | 29.00 |
| Btw collected & remitted by Gumroad (MoR) | −5.03 |
| Gumroad fee (10% + \$0.50, conservatively on the gross) | −3.36 |
| Refund allowance (5%) | −1.03 |
| **Contribution per sale** | **19.58** |
| Contribution if the sale comes via Gumroad Discover (30%) | 14.50 |

| Monthly target | Sales/month needed | Monthly visitors needed at 1% / 2% site→sale |
|---|---|---|
| €100 contribution per month | 5 | 511 / 255 |
| €500 contribution per month | 26 | 2,554 / 1,277 |
| €1,000 contribution per month | 51 | 5,108 / 2,554 |
| €2,500 contribution per month | 128 | 12,770 / 6,385 |
| €5,000 contribution per month | 255 | 25,541 / 12,770 |
| €10,000 contribution per month | 511 | 51,081 / 25,541 |

To verify at launch: whether Gumroad shows €29 **including** VAT or adds VAT on top (see `ops/LAUNCH_CHECKLIST.md`).
If it adds VAT on top, the Gumroad price is set to €23.97 so the buyer still pays €29.00. Dutch consumer law requires
the advertised price to include VAT.

## Costs
- Upfront: **€0** (Fact: nothing purchased).
- Running: **€0/month** (Cloudflare Pages + Web Analytics free plans, Gumroad has no monthly fee, GitHub Actions within the free minutes).
- Variable: Gumroad fees only (per sale, above).
- Owner's time: ~30 minutes once at launch, then ~10 minutes/month (refund clicks, reading the monthly report).
- Taxes: profit is income for the owner (see `legal_tax_nl.md`).

## Scenarios, first 12 months (Est)
| Scenario | Assumption | Paid sales / yr | Contribution / yr |
|---|---|---|---|
| Low | SEO slow; Discover gives a trickle | 40 | ≈ €780 |
| Base | Calculators rank for several long-tail terms by month 4–6; 3% of Lite users convert | 250 | ≈ €4,900 |
| High | One calculator ranks top-3 for a head term ("belasting reserveren zzp") in peak season | 900 | ≈ €17,600 |

Seasonality (Est): demand peaks in Dec–Jan (new year's admin, new tax rates) and Mar–May (aangifte IB deadline 1 May),
with smaller peaks after each quarter (VAT deadlines).
Honest expectation: the first month after launch will most likely bring €0–€100. New sites need weeks to months
before Google sends meaningful traffic, so Gumroad Discover and the free Lite are the earliest channels.
