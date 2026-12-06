# Support replies (for automated or one-click answering)

Support channel: email to the support address (forwarded from Gumroad replies). Target: answer within 2 working days.
An AI agent can draft replies from these macros; anything about refunds is executed with one click in Gumroad.

| Trigger | Reply |
|---|---|
| No download link | "Je vindt al je aankopen op gumroad.com/library (log in met het e-mailadres waarmee je betaalde). Ook even in je spam kijken. Lukt het niet, dan stuur ik het bestand direct mee." |
| Google Sheets | "Upload het bestand in Google Drive, open het en kies Bestand → Opslaan als Google Spreadsheets. Alle formules werken daar." |
| Factuur blijft leeg | "Het factuurnummer in tabblad Factuur (cel G4) moet exact gelijk zijn aan het nummer in tabblad Facturen, inclusief streepje (bijv. 2027-001)." |
| Formula shows `#NAAM?`/`#NAME?` | "Waarschijnlijk is een formulecel overschreven. Download het bestand opnieuw van gumroad.com/library en kopieer je gele invoercellen over." |
| Refund | "Geen probleem — ik heb je aankoop terugbetaald. Het bedrag staat binnen een paar werkdagen weer op je rekening. Als je wilt delen wat er miste, help je me het bestand te verbeteren." → Gumroad: Sales → refund. |
| Tax question ("klopt mijn aangifte?") | "Boekfris geeft een schatting en ik kan geen persoonlijk fiscaal advies geven. Voor jouw situatie raad ik Mijn Belastingdienst (voorlopige aanslag) of een boekhouder aan. Wat ik wel kan uitleggen: [uitleg van de betreffende berekening in het bestand]." |
| Bug report | Thank, reproduce with `product/test_workbook.py`, fix in `build_workbook.py`, rebuild, upload new file to Gumroad and send update to all buyers (Gumroad: "Send update to customers"). |
| Feature request | Log in `ops/feedback.md`; build only if it improves conversion/retention (see strategy). |
