# Automated buyer emails (Gumroad → Emails → Workflows)

Gumroad can send these automatically after purchase. They are transactional/onboarding emails for buyers;
**no marketing emails without opt-in** (Gumroad's "Send to customers who opted in" for anything promotional).

## Workflow "Boekfris 2027 onboarding" (trigger: purchase of zzp-2027)
**Day 0 — sent automatically as the receipt** (see gumroad_listing.md)

**Day 2 — Subject: 3 dingen die je in Boekfris eerst instelt**
Hoi {first_name},
1. Tabblad **Instellingen**: je bedrijfsgegevens verschijnen dan automatisch op je facturen.
2. Kies je **boekjaar** (2026 of 2027) — de juiste tarieven worden dan gebruikt.
3. Startersaftrek of KOR? Zet ze op Ja/Nee; de berekeningen passen zich aan.
Tip: gele cellen = invoer, de rest rekent vanzelf.
Vragen? Antwoord op deze mail.

**Day 7 — Subject: Mag ik je iets vragen? (review)**
Hoi {first_name},
Je werkt nu een week met Boekfris. Wil je een eerlijke review achterlaten? Positief of kritisch, allebei helpt andere zzp'ers om te kiezen.
→ Ga naar gumroad.com/library, open Boekfris en kies het aantal sterren. Dat kost 30 seconden.
Loop je ergens tegenaan? Antwoord gerust op deze mail, dan helpen we je verder.
_(Same e-mail on day 7 in the workflows for the Cashflowplanner, the Bundel and the English edition; English text below.)_

**Day 7 (English edition) — Subject: Quick favour? (review)**
Hi {first_name}, you've had Boekfris for a week now. Would you leave an honest review, positive or critical? Both help other freelancers decide.
→ Open gumroad.com/library, open Boekfris and pick your stars. It takes 30 seconds.
Stuck on something? Just reply to this e-mail.

**Day 10 — Subject: Je eerste btw-aangifte met Boekfris**
Aan het eind van elk kwartaal open je het tabblad **Btw-aangifte**. Daar staan de bedragen per rubriek, precies zoals je ze invult in Mijn Belastingdienst Zakelijk, plus de uiterste datum.
Verkoop je diensten aan bedrijven in andere EU-landen (rubriek 3b)? Vergeet dan de ICP-opgave niet.

**Day 30 — Subject: Hoe bevalt Boekfris?**
Mis je iets of liep je ergens vast? Antwoord in één zin — we lezen alles en verbeteren het bestand op basis van jouw feedback. Updates van de editie 2027 krijg je gratis.

## Workflow "Lite → 2027" (trigger: Lite download)
**Day 3 — Subject: Zo houd je je facturen en uren bij in Boekfris Lite**
Korte uitleg + link naar de gratis calculator "hoeveel belasting reserveren".
**Day 14 — Subject: Weet jij al hoeveel belasting je opzij moet zetten?**
Uitleg belastingreservering; noem Boekfris 2027 één keer, met prijs. Alleen versturen als Gumroad aangeeft dat de koper toestemming gaf voor updates (Lite-downloaders vinken dit aan bij het afrekenen).

## Annual edition (December)
Boekfris 2028: email only buyers who opted in, offer the new edition. Never auto-renew; never a subscription.

## Cross-sell (only to buyers who opted in)
**Boekfris 2027 buyers, day 45 — Subject: Zie je de btw-rekening van april al aankomen?**
Short explanation of cashflow gaps around VAT deadlines, plus a link to the Cashflowplanner (€19). Bundle buyers excluded.
**Lite users, day 21 — Subject: Je administratie compleet voor € 39**
The Bundel offer. Sent once, with an unsubscribe link.

## Review rules (Etsy anti-shilling + EU Omnibus)
Every buyer gets the same neutral request: an honest review, positive or critical. No reward, no discount, never sent only to happy customers, and no request to change a review.
Etsy also sends its own review reminder to buyers; we add no extra Etsy messages beyond the order message below.
