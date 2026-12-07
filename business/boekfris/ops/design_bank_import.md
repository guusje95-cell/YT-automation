# Design: bank import ("bankkoppeling") for Boekfris

## Decision
**CSV/XLS import inside the workbook, no live bank API.**

| Option | Verdict |
|---|---|
| Live link via PSD2/open banking (GoCardless/Nordigen, Tink, TrueLayer, Yapily…) | **No, for now.** It needs a server, a contract with a licensed provider (GoCardless reportedly stopped new sign-ups; the alternatives have no public free tier), GDPR processing of bank data on our side, and in practice a subscription, which goes against our positioning. Revisit only as a separate web app once revenue justifies it (see groeiplan milestone €5–10k per month). |
| **Import the bank's own export file** | **Yes.** Free. Works in Excel, Google Sheets, LibreOffice and Numbers. **The data never leaves the user's computer**, which is a privacy selling point. Effort for the user: about 1 minute per month. |

## User flow (must feel like 3 steps)
1. In the bank app: "Bij- en afschrijvingen downloaden" for the period (CSV, or XLS at ABN AMRO).
2. Open the file and copy everything (Ctrl+A, Ctrl+C), then in Boekfris tab **Bank** click A1 and paste.
3. Done. Boekfris recognises the bank, sorts every line into a category, marks paid invoices as paid, and shows the expenses with their VAT split. Lines it is unsure about are coloured yellow with a dropdown to choose.

## How it works (formulas only, no macros)
- **Paste area** (`Bank!A:L`, raw). A hidden helper block normalises each row to date · amount (signed) · counterparty · description.
- **Bank presets** (table in Lijsten): for each bank, the header text to recognise and the column numbers for date, amount, sign column, counterparty and description, plus the date format. Automatic detection by matching the pasted header row; a manual "Bank" dropdown as a fallback.
  - ING: `"Datum","Naam / Omschrijving","Rekening","Tegenrekening","Code","Af Bij","Bedrag (EUR)","MutatieSoort","Mededelingen"`. The amount is positive and the sign comes from "Af Bij". The date is YYYYMMDD. (Source: ING CSV importer code and the Yuki ING export article; **verify with a real export**.)
  - Rabobank: CSV with IBAN/BBAN, Munt, BIC, Volgnr, Datum, Bedrag (signed), Tegenrekening, Naam tegenpartij, Omschrijving-1/2/3. (Source: Rabobank format pages, Yuki and open-source importers; **verify the exact header**.)
  - ABN AMRO: no CSV for accounts; XLS/TXT/MT940/CAMT.053. Use the XLS. (Source: abnamro.nl downloads page; **verify the columns**.)
  - bunq, Knab, Triodos, ASN/SNS/RegioBank, Revolut Business: research each official export and add a preset; if one can't be verified, ship it later rather than guess.
- **Number and date robustness:** handle both comma and dot decimals (`SUBSTITUTE` when the value is text), YYYYMMDD and dd-mm-yyyy dates, and amounts with a +/- sign.
- **Categorisation:** a rules table (keyword → category, VAT rate, business/private), prefilled with common Dutch ones (e.g. KPN/Vodafone → telefoon 21%; NS → reizen 9%; Belastingdienst → belasting (not a cost); Albert Heijn → privé). The first matching keyword wins (`INDEX/MATCH` over `ISNUMBER(SEARCH(...))`, compatible without dynamic arrays; **test in LibreOffice**). Users can add their own rules, and a manual category column overrides the rule.
- **Invoice matching:** an incoming amount whose description contains an invoice number from Facturen, or that exactly matches an open invoice amount, sets that invoice's paid date (shown as "betaald via bank"; a paid date the user typed always wins).
- **Into the bookkeeping:** business expense lines count in Kosten totals, VAT return box 5b and the tax reserve through a "Meenemen" column (default Ja for business categories). There is a **double-count guard**: a warning when the same date and amount also exist in Kosten.
- **Privacy text** on the tab: "Je bankgegevens blijven in dit bestand op jouw computer."

## Tests (required before release)
- Fixture exports for each supported bank (fictitious data in the verified format) → expected categories, signs, dates, matched invoices and VAT totals, recalculated in LibreOffice the same way as test_workbook.
- Dot and comma decimals, empty rows, a header row pasted twice, 1,000 rows (performance).
- EN edition: translated labels, same numbers.

## Release
A free update for all buyers (version 2027.2), announced in the update e-mail. It is the main new selling point in the listings: "Importeer je bankafschrift: in 1 minuut bijgewerkt".
