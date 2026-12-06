# Deliverable 4: Financial model, pricing & unit economics

*The live model is [`model/financial_model.xlsx`](model/financial_model.xlsx). It is formula-driven: change the blue inputs on `Assumptions` / `UnitEconomics` and everything recalculates. `model/build_model.py` regenerates it. All numbers below come from that model (LibreOffice recalculation, 6 Dec 2026).*
*Labels: **[F]** fact with source · **[E]** estimate · **[A]** assumption · **[C]** conclusion.*

---

## 1. The price challenge: can it be €6–9 per day?

### 1.1 Grocery benchmark: a healthy ~2,050 kcal day, cooked yourself at Albert Heijn

Albert Heijn's site blocks automated price checks (HTTP 403) and comparison sites were bot-gated. Prices marked **[F]** come from AH product pages found via search (undated snapshots, so check in-store). **[E]** prices are my estimates and need verifying in a 30-minute shop visit (task in the 30-day plan).

| Item | Quantity | Price basis | Cost |
|---|---|---|---|
| Wholegrain oats | 60 g | AH volkoren havermout €1.45/kg [F] ([AH](https://www.ah.nl/producten/product/wi569985/ah-volkoren-havermout-fijne-vlokken)) | €0.09 |
| Semi-skimmed milk | 200 ml | €1.29–2.05/l, conflicting snapshots [E] | €0.30 |
| Banana | 1 | [E] | €0.25 |
| Wholemeal bread | 3 slices (~105 g) | AH Tijger volkoren €1.35/loaf [F, one data point] | €0.18 |
| Cheese 30+ | 30 g | [E] ~€10/kg | €0.30 |
| Hummus | 30 g | [E] | €0.20 |
| Cucumber/tomato | 100 g | [E] | €0.30 |
| Apple | 1 | [E] | €0.35 |
| Unsalted nuts | 25 g | [E] ~€14/kg | €0.35 |
| Chicken breast | 120 g | AH kipfilet 1 kg €9.99/kg [F] ([AH](https://www.ah.nl/producten/product/wi129225)) | €1.20 |
| Brown rice | 75 g dry | AH zilvervliesrijst €1.49/kg [F] ([AH](https://www.ah.nl/producten/1825/zilvervliesrijst)) | €0.11 |
| Lentils (dry) | 40 g | AH Terra bio green lentils €3.98/kg [F] ([AH](https://ah.nl/producten/product/wi469874/ah-terra-biologisch-groene-linzen)) | €0.16 |
| Vegetables (fresh/frozen mix) | 200 g | [E] ~€3/kg | €0.60 |
| Low-fat quark | 150 g | AH magere kwark €2.98/kg [F] ([AH](https://ah.nl/producten/product/wi63453/ah-magere-franse-kwark)) | €0.45 |
| Oil, spices, sauce base | | [E] | €0.25 |
| **Total, zero waste, house brands** | | | **≈ €5.10/day** |

- With realistic waste, smaller packs for one person, and some variety (fish, nicer vegetables, coffee): **€6.00–6.50/day** [E].
- Budget-institute reference for a healthy diet: **€7.76 (women 14–50) – €8.61 (men) per day** [F] ([NN/Nibud](https://www.nn.nl/Beter-met-geld/huishoudgeld.htm)).
- The DIY **dinner** inside this basket (chicken, rice, lentils, vegetables, oil) costs **€2.32** in ingredients and ~30–40 minutes of shopping, cooking and cleaning [A].
- AH/Lidl/Aldi/Jumbo differences: in the May 2026 price check, AH sits at the average, Jumbo/PLUS ~1% above, Dirk/Nettorama ~9% below average, and Aldi/Lidl moved towards the average ([Consumentenbond](https://www.consumentenbond.nl/voedingstests/prijspeiling-supermarkten)) [F]. Shopping at the cheapest chain saves roughly €0.50/day on this basket [E].

### 1.2 Side-by-side metrics

| Option | Cost/meal | €/1,000 kcal | €/g protein | Vegetables per meal | Prep | Nutrition quality |
|---|---|---|---|---|---|---|
| DIY dinner (basket above) | €2.32 | ~3.9 | ~0.06 | 200 g | 30–40 min incl. shopping & cleaning | High, if you actually do it |
| **Our M meal** | **€4.95** | **8.3** | **0.12** | **180–200 g** | **6 min** | High, by specification |
| AH Verse maaltijd 450 g | €5.99–7.49 (2 for €12) | ~11–13 [E] | n/a | not published per SKU | 4–6 min | Varies |
| Factor NL | from €5.99 | ~10.9 | ≤0.20 | n/a | 3 min | Good, chilled |
| Every (frozen, vegan) | €9.99–10.99 list / €5.99–6.59 promo | 19–23 / 11.5–13 | 0.30–0.50 | n/a | 5–10 min | Good |
| Fuel Your Body | €8.45 | ~15.4 | 0.17–0.25 | n/a | 8 min | High protein |
| Jimmy Joy shake | €1.75 | 4.4 | 0.07 | 0 g (fortified) | 1 min | Complete but not "food" |
| Takeaway (Thuisbezorgd) | ~€12–20 [A] | high | high | low | 30–45 min wait | Usually low |

**Value of convenience, priced separately:** our M meal costs €2.63 more than the DIY dinner and saves ~30–40 minutes, i.e. the customer **buys back time at about €4–5/hour** [E], and also saves the planning. Against the alternative this segment already buys (AH ready meal), we are **€1–2.50 cheaper** with a better nutrition profile.

### 1.3 Verdict on €6–9/day [C]

| Daily set-up | Price to customer | Achievable? |
|---|---|---|
| Everything prepared (breakfast, lunch, dinner, snacks) as normal food | **€11–13/day minimum** at 5k+ customers/day (DTC) | **Not in the €6–9 range.** Ingredients (~€4.9/day at scale) plus fulfilment, packaging and margin can't fit under €9. |
| Ambient powders (Huel/Jimmy Joy) | €5–7/day | Yes, but it fails "delicious normal food". |
| **1 of our meals/day + guided supermarket routine** | **€8.50–9.80/day** | **Yes, top of the range.** ~€1–1.50/day above an organised home cook, below what the segment spends today. |
| 2 of our meals/day + guided routine | €11–15/day | Above range; for people who value time more. |

**Why exactly a fully prepared €6–9 day is impossible:** at the best scale in the model (50k customers/day) the cost of goods of one main meal is ~€1.51 and fulfilment ~€0.88. A full day of 2 mains plus breakfast and snacks carries ~€4.70 of goods plus ~€1.80 of delivery = €6.50 **before** payment fees, customer service, marketing, overhead, VAT and any profit. After 9% VAT and a minimum 25% contribution margin, the floor is ~€10.50–11/day. **The lowest realistic price for a fully prepared normal-food day is ~€11/day at very large scale, and €13+ for a startup.**

---

## 2. Full unit economics by scale (per M-equivalent meal, Base costs)

"Customers per day" = customers served per day, each eating 1.5 of our meals that day. List price €4.95; average 5% discount → €4.70 paid → **€4.31 net of VAT**.

| Line (€ per meal) | 100/day | 500/day | 1,000/day | 5,000/day | 10,000/day | 50,000/day |
|---|---|---|---|---|---|---|
| Meals per month | 4,560 | 22,800 | 45,600 | 228,000 | 456,000 | 2,280,000 |
| Ingredients | 1.45 | 1.30 | 1.20 | 1.05 | 1.00 | 0.92 |
| Processing & labour | 1.60 | 0.90 | 0.70 | 0.50 | 0.42 | 0.35 |
| Packaging | 0.35 | 0.28 | 0.25 | 0.20 | 0.18 | 0.16 |
| Frozen storage | 0.10 | 0.08 | 0.06 | 0.05 | 0.05 | 0.04 |
| QC, lab, shelf-life testing | 0.33 | 0.11 | 0.08 | 0.03 | 0.02 | 0.01 |
| Waste | 5% | 4% | 3% | 2.5% | 2% | 2% |
| **COGS** | **4.02** | **2.78** | **2.36** | **1.87** | **1.70** | **1.51** |
| **Gross margin** | 0.29 (7%) | 1.54 (36%) | 1.96 (45%) | 2.44 (57%) | 2.61 (61%) | 2.81 (65%) |
| Fulfilment (12-meal box €22 → €10.50) | 1.83 | 1.42 | 1.29 | 1.08 | 1.00 | 0.88 |
| Payment fees (1.8%) | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 |
| Refunds (1.5%) | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| Customer service | 0.20 | 0.12 | 0.10 | 0.07 | 0.06 | 0.05 |
| **Contribution margin** | **−1.89 (−44%)** | **−0.15 (−3%)** | **0.42 (10%)** | **1.14 (26%)** | **1.40 (32%)** | **1.73 (40%)** |
| Marketing (blended CAC €33.75 ÷ 136 lifetime meals) | 0.25 | 0.25 | 0.25 | 0.25 | 0.25 | 0.25 |
| **Contribution after marketing** | −2.14 | −0.40 | 0.17 | 0.89 | 1.15 | 1.48 |
| Fixed overhead | 1.75 | 1.54 | 1.32 | 0.79 | 0.66 | 0.44 |
| **EBITDA per meal** | **−3.89** | **−1.93** | **−1.15** | **0.10 (2%)** | **0.50 (12%)** | **1.05 (24%)** |
| EBITDA per month | −€17.7k | −€44.0k | −€52.2k | +€23.4k | +€226k | +€2.38m |

**What falls with scale:** processing/labour (−78%, own kitchen → co-man → dedicated line), QC per meal (fixed), fulfilment (carrier rates, dense delivery zones, cheaper coolant), packaging (volume pricing), overhead per meal. **What barely moves:** ingredients (−37% at best; food is a commodity), payment fees, refunds.

**[C] Reading:** the business is structurally unprofitable below ~1,000 customers/day, breaks even around 5,000, and is attractive at 10,000+. That is why the MVP must be tiny and cheap, and why the decision to scale should rest on retention data, not on MVP profitability.

**Main assumption sources:** ingredient costs are bottom-up from recipe weights at wholesale prices of ~60–75% of AH retail [E]; co-manufacturing tolling of €0.35–0.90/meal [A, **get 3–5 quotes**]; fulfilment is built from insulated box + coolant (€5–7) + pick/pack (€1.5–2.5) + next-day carrier (€6–9). For context, Dutch frozen-meal brands charge customers €5.90–6.95 delivery below thresholds ([PrepMyMeal](https://www.prepmymeal.nl/), [Fuel Your Body](https://fuelyourbody.nl/)) [F].

---

## 3. Distribution models compared

| Model | Cost to serve per meal [E] | Margin to us | Acquisition | Control & data | Fit with price target | Verdict |
|---|---|---|---|---|---|---|
| **DTC frozen parcel (nationwide)** | €0.9–1.8 | Full margin | Paid + referral, CAC €30–60 [A] | Full | Good at €4.95 | **Stage 1–2: learn and build the brand** |
| DTC chilled, own fleet | €2–4 | Full | Same | Full | Poor | No |
| Pickup points / lockers (frozen lockers) | €0.5–1.0 | Full | Same | Full | Good, if locker partners exist | Test later in dense cities |
| **Picnic** (online grocer, 3.6m customers) | ~€0.15 to their DC | Retail margin to Picnic (~30–35% [A]) | Their traffic; promo fees | Partial | **Best route to €4.49–4.95 shelf price** | **Stage 3 (month 15–24)** |
| Supermarket retail (AH/Jumbo frozen) | ~€0.15 | 30–35% retailer margin plus listing/promo fees [A] | Shelf presence | Low | Good | Stage 4, once velocity is proven on Picnic |
| Employer / office freezers (B2B) | €0.4–0.8 | Good, bulk orders | Sales-led | Medium | Good | Side channel from year 2 (Every already does this [F]) |
| Gyms | Low volume | Medium | Partnerships | Low | Fine | Marketing channel, not a sales channel |
| B2B catering | – | Low | Tenders | Low | – | No, different business |
| Contract manufacturing for us | – | (cost side) | – | – | Essential | Yes, from month 10 |

**Retail example (shelf €4.49):** ex-VAT €4.12 → retailer margin 32% [A] → €2.80 to us − COGS €1.87 − logistics to DC €0.12 − trade spend €0.28 = **€0.53 contribution (19%)**. That is lower than mature DTC (€1.14), but with no CAC, no parcel cost and enormous reach. **[C] DTC builds the brand and the data; retail delivers the scale and the price.**

---

## 4. Business model

**Revenue model:** flexible "Voorraad" (predictive restock) rather than a fixed subscription. A 5% incentive for auto-confirm. No contracts. One-off orders allowed. **[C] Is a subscription desirable?** For cash flow yes, for customers no. Meal-subscription history shows forced subscriptions bring high trial churn and reputational damage (Factor NL reviews complain about confusing cancellation [F]). Predictive reorder captures most of the repeat benefit without the trap.

| Metric | Conservative | Base | Aggressive |
|---|---|---|---|
| Average order value (12 meals, gross incl. VAT) | €54.65 | €56.43 | €57.62 |
| Trial customers who never reorder | 50% | 40% | 30% |
| Monthly churn of retained customers | 15% | 11% | 8% |
| Boxes per retained customer per month | 1.6 | 1.9 | 2.2 |
| Revenue per retained customer per month (net) | €80 | €98 | €116 |
| Lifetime meals per acquired customer | 76 | 136 | 243 |
| Lifetime net revenue per customer | ~€320 | ~€586 | ~€1,070 |
| Paid CAC / blended CAC (incl. organic) | €60 / €51 | €45 / €33.75 | €35 / €22.75 |
| Contribution LTV at 5k-customers/day cost tier (per-meal contribution €0.70 / €1.14 / €1.40 incl. scenario price & cost multipliers) | ~€53 | ~€155 | ~€339 |
| **LTV / blended CAC** | **1.0** | **4.6** | **14.9** |
| Gross margin (at scale tier) | ~53% | 57% | 63% |

**[C]** Base-case LTV/CAC of ~4.6 at scale is healthy. In the conservative case (~1.0) the business destroys value once overhead is added. **The retention numbers decide everything; this is assumption #1 in 06.**

---

## 5. 36-month forecast (Netherlands)

**Timeline used in all scenarios:** months 1–3 validation (no sales) · months 4–9 MVP from a rented kitchen, local delivery, small marketing · month 10 switch to a co-manufacturer and national DTC · months 19–36 scale marketing. Fixed opex steps up by phase, plus scale-linked overhead of 6–8% of revenue from month 10. One-off investments: €25–30k product development (month 1), €30k MVP equipment (month 4), €60–70k co-man onboarding/tooling/MOQ (month 10). Working capital = 0.5–0.6 months of COGS. Taxes ignored (loss-making period).

### Summary

| | Conservative | Base | Aggressive |
|---|---|---|---|
| Year 1 net revenue | €0.15m | €0.50m | €1.34m |
| Year 2 net revenue | €1.11m | €5.40m | €20.1m |
| Year 3 net revenue | €2.04m | €11.9m | €57.8m |
| Year 1 / 2 / 3 EBITDA | −€0.41m / −€1.43m / −€1.65m | −€0.47m / −€1.23m / −€0.30m | −€0.45m / +€3.04m / +€14.8m |
| Month-36 revenue (monthly) | €0.18m | €1.11m | €5.70m |
| Month-36 active customers | 2,475 | 12,277 | 52,606 |
| Month-36 meals per day | 1,424 | 8,471 | 42,561 |
| First month EBITDA-positive | never (within 36m) | **month 30** | month 17 |
| **Peak funding need** | €3.7m and rising → **stop at the gate** | **€2.74m** | €0.89m |
| Cumulative marketing (36m) | €0.69m | €1.55m | €3.14m |

The aggressive case needs a second production line and Picnic/retail volume by year 3. Its year-3 figure is a ceiling, not a forecast.

### Base case by quarter

| Month | Marketing | New cust. | Active cust. | Meals/day | Net revenue | Gross margin | Contribution | EBITDA | Cum. cash |
|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 0 | 0 | 0 | – | 0 | −5,000 | −40,000 |
| 6 | 4,000 | 119 | 253 | 148 | 19,356 | 7% | −8,474 | −26,474 | −149,929 |
| 9 | 4,000 | 119 | 404 | 261 | 34,216 | 7% | −14,981 | −32,981 | −249,793 |
| 12 | 30,000 | 889 | 2,154 | 1,300 | 170,506 | 36% | −5,859 | −92,794 | −644,370 |
| 15 | 30,000 | 889 | 3,212 | 2,093 | 274,484 | 45% | 26,584 | −67,630 | −869,897 |
| 18 | 30,000 | 889 | 3,957 | 2,652 | 347,785 | 45% | 33,683 | −65,661 | −1,088,707 |
| 21 | 70,000 | 2,074 | 7,011 | 4,522 | 593,019 | 45% | 57,435 | −139,077 | −1,579,381 |
| 24 | 70,000 | 2,074 | 8,892 | 5,932 | 778,052 | 45% | 75,355 | −134,108 | −2,036,799 |
| 27 | 70,000 | 2,074 | 10,218 | 6,927 | 908,494 | 45% | 87,989 | −130,606 | −2,467,454 |
| 30 | 70,000 | 2,074 | 11,153 | 7,628 | 1,000,452 | 57% | 264,259 | 39,227 | −2,655,833 |
| 33 | 70,000 | 2,074 | 11,812 | 8,122 | 1,065,280 | 57% | 281,382 | 51,813 | −2,526,070 |
| 36 | 70,000 | 2,074 | 12,277 | 8,471 | 1,110,981 | 57% | 293,454 | 60,685 | −2,362,114 |

Note the step at month 30: crossing ~7,500 meals/day moves production into the next cost tier (bigger runs, better rates). The model uses discrete cost tiers, so in reality the improvement is more gradual, and it depends on renegotiating with the co-man.

### Conservative case by quarter

| Month | Marketing | New | Active | Meals/day | Net revenue | GM | Contribution | EBITDA | Cum. cash |
|---|---|---|---|---|---|---|---|---|---|
| 9 | 3,000 | 59 | 168 | 92 | 11,699 | −6% | −7,355 | −25,355 | −219,826 |
| 18 | 15,000 | 294 | 1,041 | 588 | 74,630 | −6% | −46,919 | −112,889 | −1,215,517 |
| 27 | 30,000 | 588 | 2,228 | 1,268 | 161,005 | 27% | −27,745 | −135,625 | −2,437,707 |
| 36 | 30,000 | 588 | 2,475 | 1,424 | 180,810 | 27% | −31,158 | −140,623 | −3,697,236 |

**[C]** With conservative retention the customer base plateaus at ~2,500, because churn eats all new customers, and the company never reaches a cost tier where contribution turns positive. **This scenario is the reason for hard stage gates** (05): you would see it by month 6–9, having spent ~€0.25m, not €3.7m.

### Aggressive case by quarter

| Month | Marketing | New | Active | Meals/day | Net revenue | GM | EBITDA | Cum. cash |
|---|---|---|---|---|---|---|---|---|
| 9 | 5,000 | 220 | 875 | 656 | 87,861 | 13% | −48,648 | −327,074 |
| 18 | 45,000 | 1,978 | 10,792 | 8,435 | 1,129,518 | 60% | 190,447 | −518,557 |
| 27 | 150,000 | 6,593 | 39,549 | 31,222 | 4,181,039 | 63% | 1,031,998 | 4,558,687 |
| 36 | 150,000 | 6,593 | 52,606 | 42,561 | 5,699,481 | 63% | 1,508,481 | 16,212,603 |

### How customer growth is derived

New customers = marketing spend ÷ paid CAC ÷ (1 − organic share). Trial customers buy one box in their first month; the share that reorders becomes "retained" and buys 1.6/1.9/2.2 boxes per month, decaying at the monthly churn rate. There is no seasonality, no price increases and no retail channel in these numbers. Retail (Picnic) is upside in the base case.

---

## 6. What it takes to reach revenue milestones (Base assumptions)

| Milestone | Meals/month | Meals/day | Active retained customers | New customers/month just to replace churn | Marketing/month just to stand still | Production implication |
|---|---|---|---|---|---|---|
| €100k/month | 23,200 | 760 | ~1,020 | ~190 | ~€6.3k | MVP kitchen insufficient → co-man needed |
| €500k/month | 115,900 | 3,800 | ~5,080 | ~930 | ~€31k | 1 co-man, 2–3 production days/week |
| €1m/month | 231,800 | 7,600 | ~10,170 | ~1,860 | ~€63k | Co-man near daily runs; Picnic listing |
| €10m/year | 193,200 | 6,350 | ~8,470 | ~1,550 | ~€52k | As above |
| €50m/year | 965,800 | 31,800 | ~42,360 (DTC-equivalent) | ~7,770 | ~€262k | Dedicated line or own plant (€3–8m capex); **requires retail + Belgium/Germany**; DTC alone would need ~4% of all SAM people in NL |

---

## 7. Investment required & funding path

| Stage | Cumulative cash need (Base) | Suggested funding | Gate to pass before the next euro |
|---|---|---|---|
| Validation (months 1–3) | ~€45k | Founder savings / friends & family; check WBSO for R&D hours ([RVO WBSO](https://www.rvo.nl/subsidies-financiering/wbso)) | ≥150 paid pre-orders; ≥7/10 blind taste score vs AH ready meal |
| MVP (months 4–9) | ~€250k | Pre-seed €250–300k (angels) | Week-8 reorder ≥35% of trial customers; ≥1.5 boxes/month for retained; co-man quote ≤€2.40 COGS at launch volume |
| National launch (months 10–18) | ~€1.1m | Seed €1.0–1.2m | CAC ≤€45; contribution margin positive at ≥1,500 meals/day; Picnic talks open |
| Scale to break-even (months 19–30) | **~€2.74m peak** | Series A €2–3m (or strategic investor) | Month-on-month churn ≤11%; contribution ≥25% |

---

## 8. Biggest financial risks

1. **Retention below plan.** The conservative case shows a ~€3.7m hole. Mitigation: stage gates; never scale marketing before cohort data.
2. **Co-man COGS 20–30% above estimate.** Delays break-even by ~12 months. Mitigation: early RFQs; design recipes around cheap components (legumes, thigh not breast); price architecture S/M/L lets you move M to €5.25 if needed.
3. **Fulfilment cost.** Dry ice and insulated boxes are a large, sticky cost. Mitigation: 12-meal minimum, delivery-day batching, regional frozen lockers, Picnic.
4. **Food-cost inflation.** Mitigation: 2–3 price steps a year are normal in grocery; the S/M/L structure hides small increases; legume-rich recipes are cheaper to protect.
5. **Inventory write-offs** at co-man MOQ while volumes are small. Mitigation: fewer SKUs at launch (8 × 2 sizes); shared sauces/components.
6. **Discount addiction** (meal kits' disease). Mitigation: capped intro offer (€10 off first box), referral rather than deep discounts.
