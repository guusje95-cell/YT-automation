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
3. Done. Boekfris recognises the bank, marks paid invoices as paid, and **suggests** a category for each line. The user checks the yellow lines (business or private?) with a dropdown, once per new shop: after that their own rule handles it. Only confirmed business lines count.

## How it works (formulas only, no macros)
- **Paste area** (`Bank!A:L`, raw). A hidden helper block normalises each row to date · amount (signed) · counterparty · description.
- **Bank presets** (table in Lijsten): for each bank, the header text to recognise and the column numbers for date, amount, sign column, counterparty and description, plus the date format. Automatic detection by matching the pasted header row; a manual "Bank" dropdown as a fallback.
  - ING: `"Datum","Naam / Omschrijving","Rekening","Tegenrekening","Code","Af Bij","Bedrag (EUR)","MutatieSoort","Mededelingen"`. The amount is positive and the sign comes from "Af Bij". The date is YYYYMMDD. (Source: ING CSV importer code and the Yuki ING export article; **verify with a real export**.)
  - Rabobank: CSV with IBAN/BBAN, Munt, BIC, Volgnr, Datum, Bedrag (signed), Tegenrekening, Naam tegenpartij, Omschrijving-1/2/3. (Source: Rabobank format pages, Yuki and open-source importers; **verify the exact header**.)
  - ABN AMRO: no CSV for accounts; XLS/TXT/MT940/CAMT.053. Use the XLS. (Source: abnamro.nl downloads page; **verify the columns**.)
  - bunq, Knab, Triodos, ASN/SNS/RegioBank, Revolut Business: research each official export and add a preset; if one can't be verified, ship it later rather than guess.
- **Number and date robustness:** handle both comma and dot decimals (`SUBSTITUTE` when the value is text), YYYYMMDD and dd-mm-yyyy dates, and amounts with a +/- sign.
- **Categorisation is a suggestion; the user decides.** The same shop can be business or private: Albert Heijn (office coffee or lunch for a client), bol.com, Amazon, Action, a petrol station, a restaurant. Rules therefore come in three types:
  - **Sure** (counts automatically): payments that match an own invoice (income); payments to/from the Belastingdienst (tax, not a cost); transfers between own accounts (internal); **the user's own rules** (e.g. "Adobe" → software, business, 21%).
  - **Suggestion** (prefilled, needs a tick): typical business suppliers (KPN/Vodafone telefoon, NS reizen, hosting, software). Shown light-yellow with "Zakelijk?" prefilled as Ja; the user confirms per line or all at once.
  - **Check** (no default): supermarkets, webshops, petrol, restaurants and everything unknown. Shown yellow; the user picks business or private and a category from a dropdown, and can save it as their own rule in one step ("altijd zakelijk" for that counterparty/description).
- **Nothing reaches the VAT return or the tax reserve until it is confirmed.** Only lines marked "Zakelijk: Ja" (by a sure rule or by the user) count. The Btw-aangifte and the Dashboard show "nog N regels te controleren" until that number is 0.
- **Receipt reminder:** VAT is only deductible with an invoice or receipt in the business's name. Confirmed business lines without a ticked "bon bewaard" get a quiet reminder; a bank line alone is no proof.
- Matching rules: the first matching keyword wins (`INDEX/MATCH` over `ISNUMBER(SEARCH(...))`, compatible without dynamic arrays; **test in LibreOffice**); a manual category always overrides.
- **Invoice matching:** an incoming amount whose description contains an invoice number from Facturen, or that exactly matches an open invoice amount, sets that invoice's paid date (shown as "betaald via bank"; a paid date the user typed always wins).
- **Into the bookkeeping:** business expense lines count in Kosten totals, VAT return box 5b and the tax reserve through a "Meenemen" column (default Ja for business categories). There is a **double-count guard**: a warning when the same date and amount also exist in Kosten.
- **Privacy text** on the tab: "Je bankgegevens blijven in dit bestand op jouw computer."

## Tests (required before release)
- Fixture exports for each supported bank (fictitious data in the verified format) → unconfirmed lines are not counted, confirmed and user-rule lines are counted; expected categories, signs, dates, matched invoices and VAT totals, recalculated in LibreOffice the same way as test_workbook.
- Dot and comma decimals, empty rows, a header row pasted twice, 1,000 rows (performance).
- EN edition: translated labels, same numbers.

## Release
A free update for all buyers (version 2027.2), announced in the update e-mail. It is the main new selling point in the listings: "Importeer je bankafschrift: in 1 minuut bijgewerkt".
