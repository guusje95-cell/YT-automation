"""Weighted scoring of 20 zero-capital business opportunities (scores 1-10, higher = better for us;
for 'competition', 'CAC difficulty', 'complexity' and 'legal risk' a HIGH score means LOW competition/difficulty/risk)."""
W = {"zero_cost": 3, "automation": 3, "margin": 2.5, "demand": 2.5, "time_to_rev": 2.5,
     "competition": 2, "scalability": 2, "cac": 2, "complexity": 2, "legal": 2}
# order: zero_cost automation margin demand time_to_rev competition scalability cac complexity legal
O = {
 "NL zzp-administratie spreadsheet (Gumroad, MoR) + free calculator site": (10, 8, 9, 7, 8, 6, 7, 6, 8, 8),
 "English budget/finance spreadsheet templates (Etsy/Gumroad)":        (8, 8, 9, 8, 7, 2, 7, 4, 8, 8),
 "Notion templates (productivity/finance)":                             (9, 8, 9, 6, 6, 2, 7, 4, 7, 8),
 "Faceless YouTube channel (existing Parsec Notes pipeline)":           (10, 7, 8, 7, 2, 4, 8, 5, 4, 6),
 "Print-on-demand apparel/mugs":                                        (7, 6, 4, 7, 5, 2, 6, 3, 6, 6),
 "Dropshipping store":                                                  (3, 5, 3, 7, 4, 2, 6, 2, 3, 4),
 "Micro-SaaS for NL webshops (overlaps owner's Retourwinst)":           (7, 8, 9, 6, 3, 6, 9, 4, 3, 6),
 "Micro-SaaS: AI invoice/receipt extractor (needs API spend)":          (4, 9, 7, 6, 3, 3, 9, 4, 3, 5),
 "AI-written e-books on Amazon KDP":                                    (9, 8, 7, 5, 6, 2, 6, 4, 7, 4),
 "Affiliate SEO site (bookkeeping software NL)":                        (9, 8, 9, 6, 2, 4, 7, 4, 7, 7),
 "Programmatic SEO data site (ads revenue)":                            (9, 9, 9, 5, 2, 4, 8, 4, 6, 6),
 "B2B lead lists from public data":                                     (8, 7, 8, 6, 5, 4, 6, 3, 5, 3),
 "Automated competitor-monitoring reports (B2B subscription)":          (8, 8, 8, 5, 4, 6, 7, 3, 5, 7),
 "Stock photos / AI art on marketplaces":                               (9, 8, 9, 5, 4, 1, 6, 3, 8, 5),
 "Figma/Canva design kits":                                             (9, 8, 9, 6, 5, 2, 7, 4, 7, 8),
 "WordPress/Shopify themes or plugins":                                 (8, 6, 9, 6, 3, 2, 8, 4, 3, 7),
 "Online course (no face; slides + TTS)":                               (9, 6, 9, 6, 4, 3, 7, 3, 5, 7),
 "Paid newsletter (niche data)":                                        (9, 7, 9, 5, 2, 4, 7, 3, 6, 7),
 "Chrome extension with freemium":                                      (8, 7, 8, 5, 3, 4, 8, 4, 4, 6),
 "Marketplace arbitrage / reselling":                                   (2, 3, 4, 7, 6, 3, 4, 4, 2, 4),
}
tot = sum(W.values())
rows = sorted(((sum(w * s for w, s in zip(W.values(), v)) / tot, k, v) for k, v in O.items()), reverse=True)
print("| # | Opportunity | " + " | ".join(W) + " | **Weighted** |")
print("|---|---|" + "---|" * len(W) + "---|")
for i, (sc, k, v) in enumerate(rows, 1):
    print(f"| {i} | {k} | " + " | ".join(map(str, v)) + f" | **{sc:.2f}** |")
