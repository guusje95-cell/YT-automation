# Deliverable 6: Risk assessment (red team) and legal & regulatory feasibility

*Labels: **[F]** fact · **[E]** estimate · **[A]** assumption · **[C]** conclusion. This is a research summary, not legal advice. Have a food-law specialist review the labels and claims before launch.*

---

## Part A. Red team: trying to kill the business

Written as a sceptical investor would.

| # | Attack | Why it could be fatal | Mitigation | Residual risk |
|---|---|---|---|---|
| 1 | **Why would consumers not buy it?** | "Frozen ready meal" carries a low-quality image; people believe they *should* cook; €4.95 is 2× the DIY cost | Compete against what they actually do (AH ready meal €6–7.49, takeaway), not against their ideal self; blind tests and reviews; food photography plus a garnish sachet for freshness | Medium |
| 2 | **Why would they stop?** | Boredom, life change (partner, holiday), freezer full, novelty gone; meal-kit retention historically ~48% at 6 months at best [F, old data] | Predictive reorder instead of a subscription trap; quarterly menu rotation; S/M/L lets usage shift (e.g. lunches); win-back campaigns with new dishes | **High: assumption #1** |
| 3 | **Why prefer normal supermarket food?** | Cheaper, flexible, social, immediate | We don't fight cooking; we replace *the evenings you weren't going to cook anyway*. Later we join the supermarket (Picnic/AH) rather than compete with it | Medium |
| 4 | **Why might the price target be impossible?** | A fully prepared day can't be €6–9 (04, §1.3) | Reframed: €4.95 per meal, €8.50–9.80 per day with one meal + groceries; cost tiers proven by co-man quotes before scaling | Medium: **assumption #2** |
| 5 | **Why might customers reject personalised nutrition?** | Data entry is friction; people distrust "algorithms"; health data is sensitive | 3-question onboarding; personalisation = **size**, not a medical plan; advanced mode optional | Low |
| 6 | **Why might the food become boring?** | 12–16 dishes is a small universe | Rotation rules, cuisine and texture spread, seasonal dishes, garnish sachets, kill the worst 2 dishes quarterly | Medium |
| 7 | **Why could production become too complex?** | S/M/L × 12 recipes = 36 SKUs; co-man MOQs; allergens | Launch with M/L only, 8–12 recipes; shared components and sauces; same tray format; allergen-segregated scheduling at the co-man | Low-medium |
| 8 | **Why could distribution destroy margins?** | Frozen parcel €10.50–22 per box; dry ice, insulated boxes, failed deliveries | 12-meal minimum; route density in Randstad; delivery-day batching; Picnic and frozen lockers; never ship <12 meals | High at small scale, medium at 5k+/day |
| 9 | **Why might the health proposition be hard to substantiate?** | EU claims law forbids most health claims; "healthy" is vague; nutrient values vary per batch | Claim only authorised nutrition claims ("high protein", "high fibre") after lab tests; publish the standard as facts (grams of vegetables), not health promises; lab-verify every SKU | Low if disciplined |
| 10 | **Why might supermarkets copy it?** | AH already has "protein" ready meals and Iglo protein bowls [F]; they control the shelf and the price | Speed and brand; nutrition-standard credibility; DTC data on which dishes retain; then become the brand supermarkets *list* rather than fight (yfood/Jimmy Joy route into AH [F]) | **High; there is no technology moat** |
| 11 | **Why might customers not want subscriptions?** | Subscription fatigue; Factor NL reviews complain about cancellation [F]; EU/NL law tightening | No subscription; predictive reorder; one-click cancel | Low |
| 12 | **Food safety & regulatory risk** | A Listeria/allergen incident ends a young brand; mislabelled allergens = recall | Frozen, cook-before-eating products (lower risk than chilled ready-to-eat); certified co-man (IFS/BRC); HACCP; allergen matrix; product liability insurance; recall plan | Low-medium |
| 13 | Freezer space (extra) | Singles in small flats have 2–3 freezer drawers; 12 meals ≈ 14 litres [E] | Flat stackable trays; 12-meal box designed to fit 2 drawers; communicate on the site; S size | Medium; **test in the pilot** |
| 14 | Founder/execution risk (extra) | Food + ops + growth at once | Co-man model; hire an ops lead and food technologist early; dietitian advisor | Medium |

### The three assumptions that could destroy the business

| # | Assumption | Killer threshold | Cheapest, fastest test | Cost / time |
|---|---|---|---|---|
| **1** | **Repeat:** enough people will eat a rotating menu of 8–16 frozen meals several times a week, for months | Week-8 reorder <30% of trial customers, or retained customers <1.3 boxes/month | Paid concierge pilot: 40–60 customers, full price, measure 2nd and 3rd purchase without pushing | €6–10k, 8 weeks |
| **2** | **Cost:** a 450 g meal meeting the nutrition spec and tasting ≥7/10 can be co-manufactured at ≤€2.40 at launch and ≤€1.90 at scale | Quotes >€2.80 at launch volume and >€2.20 at 150k meals/month | RFQs to 3–5 approved frozen-meal co-mans with 3 detailed specs; blind tests on their samples | ~€1k samples, 4–6 weeks |
| **3** | **Acquisition:** blended CAC ≤€45 (or, in retail, enough sales velocity) | Cost per paid deposit >€40 across 3 creative angles | €3–5k Meta/TikTok smoke test to a pre-order page with €10 deposit | €3–5k, 3 weeks |

If #1 fails, **do not scale DTC**. The fallback is a retail-only brand pitched to Picnic/AH with blind-test data, or stopping. If #2 fails, test whether a €5.45 M price still converts. If not, stop. If #3 fails but #1 passes, go retail-first earlier.

---

## Part B. Legal and regulatory requirements (Netherlands → EU)

### B1. Business set-up & food safety

| Topic | Requirement | Source |
|---|---|---|
| Food business registration | Every food business must register with the NVWA (via MijnNVWA) and confirm details yearly. | [F] [Ondernemersplein – registratie en erkenning NVWA](https://ondernemersplein.overheid.nl/wetten-en-regels/registratie-en-erkenning-door-de-nederlandse-voedsel-en-warenautoriteit-nvwa/), [KHN](https://khn.nl/nieuws/werk-je-met-voedsel-dan-moet-je-je-opnieuw-registreren-via-mijnnvwa) |
| Approval (erkenning) | Businesses handling products of animal origin (meat, fish, dairy, eggs) can need approval under Reg. (EC) 853/2004. Supplying only consumers directly (retail) is generally registration-only; **supplying other businesses (e.g. Picnic, supermarkets) usually requires approval**, which is why a certified co-man with erkenning is used from month 10. Confirm the MVP status with the NVWA. | [F/A] [NVWA vleesproducten erkenning](https://nvwa.nl/onderwerpen/erkenningen-registraties-en-vergunningen/aanvragen-en-informatie-per-bedrijfstype-product-of-activiteit/vleesproducten-erkenning); 853/2004 retail exemption, **to verify** |
| Hygiene & HACCP | Reg. (EC) 852/2004: hygiene and a HACCP-based food safety system; use an approved hygiene code where applicable | Reg. 852/2004 ([EUR-Lex](https://eur-lex.europa.eu/eli/reg/2004/852/oj)) |
| Microbiological criteria & shelf-life validation | Reg. (EC) 2073/2005, e.g. Listeria monocytogenes criteria for ready-to-eat foods; shelf-life studies/challenge tests where relevant | [EUR-Lex 2073/2005](https://eur-lex.europa.eu/eli/reg/2005/2073/oj) |
| Traceability | Reg. (EC) 178/2002 art. 18: one step back, one step forward; recall procedures | [EUR-Lex 178/2002](https://eur-lex.europa.eu/eli/reg/2002/178/oj) |
| Quick-frozen foods & cold chain | Quick-frozen foods must be kept at ≤ −18 °C (Directive 89/108/EEC) with temperature monitoring (Reg. 37/2005); labels must say the product is quick-frozen and not to refreeze after thawing | [EUR-Lex 89/108](https://eur-lex.europa.eu/eli/dir/1989/108/oj), [37/2005](https://eur-lex.europa.eu/eli/reg/2005/37/oj). Dry-ice parcels must be validated to stay frozen through delivery (+ buffer). |
| Food contact materials | Reg. (EC) 1935/2004; plastics Reg. (EU) 10/2011; declaration of compliance from tray suppliers | [EUR-Lex 1935/2004](https://eur-lex.europa.eu/eli/reg/2004/1935/oj) |
| Single-use plastics (NL) | NL restricts single-use plastic cups and food containers for takeaway/delivery meals. **Check whether frozen retail meals fall under it** (most likely not, as they are not for immediate consumption); prefer paperboard trays anyway | [F] [Ondernemersplein – catering aan huis](https://ondernemersplein.overheid.nl/stappenplan-starten-met-catering-aan-huis/); **to verify with a specialist** |
| Packaging EPR | Dutch producer responsibility for packaging (Afvalfonds Verpakkingen) once thresholds are exceeded | to verify thresholds |

### B2. Labelling (Reg. (EU) 1169/2011)

- Mandatory particulars: name, ingredients, the **14 allergens** emphasised, quantity, date (best-before for frozen), storage and use instructions, operator name/address, nutrition declaration (energy, fat, saturates, carbohydrate, sugars, protein, salt) per 100 g, optionally per portion ([EUR-Lex 1169/2011](https://eur-lex.europa.eu/eli/reg/2011/1169/oj)).
- **Distance selling (Art. 14):** all mandatory information except the date must be available *before purchase* on the website, so every dish page needs the full label.
- Precautionary allergen labelling ("may contain") only after a genuine cross-contact risk assessment at the co-man.
- **Nutri-Score** is voluntary in NL. Our recipes should score A/B, which is a useful, legal, visual health signal. (Verify current NL status.)

### B3. Nutrition & health claims: the "complete nutrition" question

| Point | Finding |
|---|---|
| Nutrition claims | Only claims listed in the Annex to Reg. (EC) 1924/2006, under its conditions, may be used. E.g. "high protein" (≥20% of energy from protein), "high fibre" (≥6 g/100 g or 3 g/100 kcal), "source of fibre", "low salt". [F] [European Commission – nutrition claims](https://food.ec.europa.eu/food-safety/labelling-and-nutrition/nutrition-and-health-claims/nutrition-claims_en), [Reg. 1924/2006 consolidated](https://eur-lex.europa.eu/eli/reg/2006/1924/2014-12-13/eng/xhtml) |
| Health claims | Only authorised claims (Reg. (EU) 432/2012 list) with their conditions of use. "Supports your health/immune system" etc. needs an authorised claim tied to a nutrient present in significant amounts. |
| **"Nutritionally complete"** | **Not an authorised nutrition claim** in the 1924/2006 Annex. On a normal food it risks being treated as an unauthorised nutrition claim or misleading information (Art. 7, 1169/2011). Some meal-replacement brands use the phrase; that is their regulatory risk, and enforcement practice varies by member state. **[C] Do not use "complete", "complete nutrition" or "covers all your needs".** Our meals are not complete anyway; the *day* is, with groceries. |
| Meal replacement for weight control | Can carry two authorised health claims (weight loss / weight maintenance) only if the product meets compositional conditions, now in Reg. 432/2012 as amended by Reg. (EU) 2016/1413 ([legislation.gov.uk copy of 2016/1413](https://www.legislation.gov.uk/eur/2016/1413/data.pdf)). Our mains are not designed for this; **avoid "replaces a meal for weight control" language.** |
| Total diet replacement for weight control | "Food for specific groups" under Reg. (EU) 609/2013, with strict composition rules in Delegated Reg. (EU) 2017/1798, where **nutrition and health claims are prohibited** (except "added fibre" at ≥10 g). [F] [EUR-Lex 2017/1798](https://eur-lex.europa.eu/eli/reg_del/2017/1798/oj). **[C] Our concept must stay "normal food". Never present the system as a whole-diet replacement.** |
| Weight-loss messaging | General statements like "helps you lose weight" are health claims and need authorisation. Allowed: factual information ("600 kcal, 40 g protein, 200 g vegetables"), Nutri-Score, sizes. Personal plans are information services; keep them factual and add a GP/dietitian referral for medical situations. |
| "Schijf van Vijf" | The Voedingscentrum controls use of its name and logo; product-logo use is not available to companies as a quality mark (**verify the current rules** with the Voedingscentrum before using the name in marketing). Safer: "built on the Dutch dietary guidelines (Gezondheidsraad 2015/2025)" plus published numbers. |
| Supplements (optional add-ons) | Directive 2002/46/EC and the Dutch Warenwetbesluit voedingssupplementen: notification and labelling. Reason to start with a partner rather than own products. |

### B4. Data protection (GDPR)

- Weight, BMI, goals linked to weight, allergies/intolerances and any medical condition are very likely **data concerning health** (GDPR Art. 9). Processing needs **explicit consent**, data minimisation, a DPIA if done at scale, and EU-hosted processors with DPAs ([GDPR text](https://eur-lex.europa.eu/eli/reg/2016/679/oj); Dutch regulator: [Autoriteit Persoonsgegevens](https://www.autoriteitpersoonsgegevens.nl/)).
- Design choice that lowers risk **and** improves conversion: store the **size choice** and food preferences, compute energy needs client-side, and make weight/height optional and deletable. Treat allergy data as health data.
- Marketing: cookie consent (Telecommunicatiewet), email/SMS opt-in.

### B5. Online sales & subscriptions

- Consumer law (Directive 2011/83/EU, implemented in the Dutch Civil Code): right of withdrawal **does not apply** to goods liable to deteriorate rapidly. Frozen food is commonly treated as such, but state it clearly in the terms ([EUR-Lex 2011/83](https://eur-lex.europa.eu/eli/dir/2011/83/oj)).
- Subscription-type contracts: NL law requires online cancellation as easily as sign-up, and tacitly renewed contracts must be terminable monthly. The EU "withdrawal button" rules for online contracts (Directive (EU) 2023/2673) apply from mid-2026. **Our no-subscription "Voorraad" model sidesteps most of this, but still needs a one-click stop.**
- Price indication: show the price per meal **and** the unit price per kg where required (Besluit prijsaanduiding producten).
- VAT: food at the 9% low rate [F, used in model]; delivery fees follow the main supply.

### B6. Regulatory roadmap & cost (estimates)

| When | Action | Cost [E] |
|---|---|---|
| Month 1 | NVWA registration; food-law consultant review of business model & claims | €1.5–3k |
| Months 2–3 | HACCP plan, allergen matrix, label templates, lab nutrient analysis per recipe (~€250–500 each) | €3–6k |
| Months 3–9 | Shelf-life/frozen-transport validation; product liability insurance; recall plan | €2–5k + insurance |
| Month 9–10 | Co-man audit (IFS/BRC certificate, erkenning), spec sign-off, legal label review per SKU | €3–5k |
| Ongoing | Claims review for every campaign; GDPR DPIA & privacy policy | €2–4k/yr |

**[C] Regulatory feasibility: good**, provided the company stays a normal-food brand, avoids "complete"/weight-control claims, and uses an approved co-manufacturer for any B2B or retail supply.
