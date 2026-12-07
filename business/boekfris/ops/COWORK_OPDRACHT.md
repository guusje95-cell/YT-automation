# Cowork-opdracht: Boekfris online zetten

_Plak alles onder de streep in Claude Cowork (desktop-app, met Claude in Chrome), nadat je zelf de stappen
"Wat alleen jij doet" uit `ops/LAUNCH_CHECKLIST.md` hebt gedaan: ingelogd op Gumroad (uitbetaling ingesteld),
Cloudflare en GitHub in Chrome._

---

Je zet de webshop en website van mijn merk **Boekfris** online. Alles is al gemaakt en staat in mijn GitHub-repository
`guusje95-cell/YT-automation`, branch `claude/ai-entrepreneur-business-hbedva`, map `business/boekfris/`.
Ik ben in Chrome ingelogd op GitHub, Gumroad en Cloudflare.

**Harde regels:**
- Betaal niets, start geen proefperiode of betaald abonnement, en vul geen bank- of betaalgegevens in. Als iets geld kost, stop je en vraag je het mij.
- Accepteer geen nieuwe voorwaarden en maak geen nieuwe accounts zonder het mij eerst te vragen.
- Plak nooit een token, wachtwoord of geheime sleutel in de chat. Een token gaat alleen rechtstreeks in GitHub Secrets.
- Schrijf geen reviews, testimonials of claims die niet in de teksten staan. Gebruik de teksten letterlijk.
- Twijfel je, stop dan en vraag het mij.

**Stap 0: controle.** Open op github.com de repository `guusje95-cell/YT-automation`. Staat er naast de naam "Public" in plaats van "Private"? Stop dan en meld: "repository is nog openbaar". De betaalde bestanden mogen niet openbaar zijn.

**Stap 1: bestanden ophalen.**
Download op github.com de branch `claude/ai-entrepreneur-business-hbedva` als zip (Code → Download ZIP, na het kiezen van de branch) en pak hem uit in Downloads.
Je hebt dan nodig:
- de werkboeken in `business/boekfris/product/dist/`;
- de afbeeldingen in `business/boekfris/sales/` en `business/boekfris/site/assets/img/`;
- de teksten in `business/boekfris/sales/gumroad_listing.md` en `business/boekfris/sales/emails.md`.

**Stap 2: Gumroad, zes producten.**
Zet eerst de valuta van het account op EUR (Settings), als dat nog niet zo is.
Maak daarna voor Product 1 t/m 6 in `gumroad_listing.md` een "Digital product" aan, en houd je daarbij aan dat bestand. Maak daarna ook **Product 7 t/m 9** (verborgen update-producten, €0, niet op het profiel en niet in Discover, met de slug uit het bestand):
- naam, URL-slug en prijs;
- samenvatting en beschrijving, letterlijk overgenomen;
- de genoemde bestanden uploaden;
- cover `gumroad-cover-1280x720.png`, thumbnail `gumroad-thumb-720.png`, plus de genoemde screenshots;
- het bedankbericht en 14 dagen terugbetaling.

Publiceer elk product.

**Stap 3: btw-weergave controleren.**
Open Product 1 in een incognitovenster. Staat bij het afrekenen "€29 + btw" in plaats van €29 totaal, zet de prijzen dan exclusief btw:
- 29 → 23,97
- 19 → 15,70
- 39 → 32,23

Meld wat je zag.

**Stap 4: upsells en e-mails.**
- Stel de cross-sell/upsells in volgens het laatste hoofdstuk van `gumroad_listing.md`.
- Maak onder Emails → Workflows de flows uit `emails.md`, alleen voor kopers, inclusief de review-mail op dag 7 voor elk betaald product.

**Stap 5: token voor het weekrapport.**
- Maak in Gumroad Settings → Advanced een application aan ("Boekfris rapport"), met redirect-URI `http://localhost`, en genereer een access token.
- Ga op github.com naar repository Settings → Secrets and variables → Actions → New repository secret.
- Naam: `GUMROAD_ACCESS_TOKEN`. Plak het token daar en nergens anders.

**Stap 6: website op Cloudflare Pages (gratis).**
Ga naar Cloudflare → Workers & Pages → Create → Pages → Connect to Git. Koppel GitHub als dat gevraagd wordt (alleen deze repository) en kies `YT-automation`.
- Project name: `boekfris`
- Production branch: `claude/ai-entrepreneur-business-hbedva`
- Build command: `python3 business/boekfris/site/build.py --production`
- Build output directory: `business/boekfris/site/dist`

De eerste build mag mislukken met "Refusing production build". Dat is de bedoeling: Claude vult de productlinks in en pusht, en dan bouwt Cloudflare opnieuw.
Zet daarna onder het project Metrics → Web Analytics aan.

**Stap 7: rapporteer aan mij, in deze vorm:**
```
gumroad_full: <url product 1>
gumroad_lite: <url product 2>
gumroad_cashflow: <url product 3>
gumroad_bundle: <url product 4>
gumroad_en: <url product 5>
gumroad_en_lite: <url product 6>
update_nl: <url product 7>
update_en: <url product 8>
update_cashflow: <url product 9>
btw-weergave: <wat je zag en wat je hebt aangepast>
cloudflare: <url van het project, status van de eerste build>
problemen: <alles wat niet lukte>
```

---

# Deel B: Etsy (pas plakken nadat je zelf de Etsy-shop hebt geopend én Claude heeft gemeld dat de update-pdf's klaarstaan)

_Wat alleen jij doet: een Etsy-verkopersaccount openen met de shopnaam `Boekfris`, en zelf je identiteit, je bankrekening voor uitbetaling en je betaalkaart voor de Etsy-kosten invullen. Een eventuele eenmalige openingsvergoeding betaal je zelf; je akkoord voor Etsy is gegeven. Daarna plak je het stuk hieronder in Cowork._

---

Je zet mijn vier Boekfris-producten op Etsy. Ik ben ingelogd op Etsy (Shop Manager) en GitHub. Dezelfde harde regels als hiervoor gelden: niets betalen behalve de normale advertentiekosten van $0,20 per listing, geen bankgegevens, geen tokens in de chat, en teksten letterlijk overnemen.

1. Gebruik de uitgepakte zip uit deel A. Heb je die niet meer, download hem dan opnieuw van de branch `claude/ai-entrepreneur-business-hbedva`.
2. Volg in `business/boekfris/sales/etsy/listings.md` eerst **Shop settings**:
   - secties, aankondiging, About, beleid en de "Message to buyers";
   - mijn btw-id: vraag het mij en vul het in bij de Etsy-instellingen;
   - laat Offsite Ads aan staan.
3. Maak listing 1 t/m 4 precies zoals in dat bestand:
   - titel, 13 tags, beschrijving, prijs en de digitale bestanden, inclusief de update-pdf uit `sales/etsy/updates/`;
   - alle afbeeldingen uit `sales/etsy/<map>/`, in volgorde, met 01 als eerste.
4. **Btw-controle:** bekijk listing 1 als koper uit Nederland, bijvoorbeeld in een incognitovenster.
   - Wordt de btw bovenop €29 gerekend? Pas dan de vier prijzen aan naar de "excl."-bedragen in het bestand.
   - Meld wat je zag.
5. Rapporteer: de vier Etsy-links, de btw-weergave, of er een openingsvergoeding was en hoe hoog, en wat niet lukte.

---

# Deel C: wekelijkse publicatie (eenmalig instellen als geplande taak in Cowork)

_Maak in Cowork een geplande taak, elke woensdag om 10:00, met de tekst hieronder. Je computer en Chrome moeten op dat moment aan staan, met de logins op GitHub, Gumroad en Etsy._

---

Open op github.com, in de repository `guusje95-cell/YT-automation` op de branch `claude/ai-entrepreneur-business-hbedva`, het bestand `business/boekfris/ops/publish_queue.md`.

Staat er geen item met status `ready`? Stop dan en meld "niets te publiceren".

Anders doe je per `ready`-item:
1. Download de genoemde bestanden en afbeeldingen. Een bestand open je op GitHub en download je met de knop "Download raw file".
2. Maak het product (Gumroad) en/of de listing (Etsy) precies volgens het genoemde listing-bestand.

Dezelfde harde regels als in deel A en B gelden: niets betalen behalve de normale Etsy-listingkosten, geen bankgegevens, geen geheimen in de chat, teksten letterlijk overnemen, en bij twijfel stoppen.

Sluit af met een rapport: per item de nieuwe links, en wat niet lukte.
