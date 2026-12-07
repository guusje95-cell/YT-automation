"""English edition of the Boekfris workbook (for international freelancers in the Netherlands).

translate_wb(wb) rewrites an in-memory workbook built by build_workbook.py: cell text, string literals inside
formulas, data-validation lists, conditional formats, sheet names and defined names. It raises if any Dutch
text is left without a translation, so the English edition can never ship half-translated.
Official Dutch terms are kept in brackets where users will meet them in the Belastingdienst portal.
"""
import re

SHEETS = {"Start": "Start", "Dashboard": "Dashboard", "Instellingen": "Settings", "Facturen": "Invoices", "Factuur": "Invoice",
          "Kosten": "Expenses", "Uren": "Hours", "Kilometers": "Mileage", "Investeringen": "Assets", "Herinnering": "Reminder",
          "Btw-aangifte": "VAT return", "Belasting reserveren": "Tax reserve", "Lijsten": "Lists"}

T = {
 # start sheet
 "Boekfris — Zzp-administratie 2027": "Boekfris — Dutch Freelancer Admin 2027 (English edition)",
 "Boekfris — Zzp-administratie Lite": "Boekfris — Dutch Freelancer Admin Lite (English edition)",
 "Facturen, uren, kosten, kilometers, btw-aangifte en belastingreservering in één bestand. Geen abonnement.":
   "Invoices, hours, expenses, mileage, Dutch VAT return and income-tax reserve in one file. No subscription.",
 "Zo begin je (5 minuten)": "Getting started (5 minutes)",
 "1. Vul het tabblad Instellingen in: je bedrijfsgegevens, boekjaar en betaaltermijn.": "1. Fill in the Settings tab: your business details, tax year and payment term.",
 "2. Gele cellen zijn invoer. Witte/grijze cellen rekenen automatisch — die hoef je niet aan te raken.": "2. Yellow cells are input. White/grey cells calculate automatically — no need to touch them.",
 "3. Nieuwe factuur? Voeg een regel toe in Facturen (meerdere regels met hetzelfde factuurnummer = één factuur met meerdere regels).":
   "3. New invoice? Add a line in Invoices (several lines with the same invoice number = one invoice with several lines).",
 "4. Typ het factuurnummer in tabblad Factuur → printen of 'Opslaan als PDF'.": "4. Type the invoice number in the Invoice tab → print or 'Save as PDF'.",
 "5. Kosten, Uren en Kilometers bijhouden zoals ze komen. Bonnetjes bewaar je apart (bewaarplicht 7 jaar).":
   "5. Record Expenses, Hours and Mileage as they come. Keep receipts separately (7-year retention obligation).",
 "   Aankopen vanaf € 450 (laptop, camera): btw via Kosten, het bedrag zelf in Investeringen (afschrijving + KIA gaan automatisch).":
   "   Purchases from € 450 (laptop, camera): VAT via Expenses, the amount itself in Assets (depreciation + KIA are automatic).",
 "   Klant betaalt niet? Tabblad Herinnering maakt de brief, met wettelijke rente en incassokosten.":
   "   Client not paying? The Reminder tab writes the letter, with statutory interest and collection costs.",
 "6. Elk kwartaal: tabblad Btw-aangifte toont de bedragen per rubriek voor Mijn Belastingdienst Zakelijk.":
   "6. Every quarter: the VAT return tab shows the amount per box (rubriek) to enter in Mijn Belastingdienst Zakelijk.",
 "7. Tabblad Dashboard: omzet, winst, urencriterium-voortgang, openstaande facturen en hoeveel je opzij moet zetten.":
   "7. Dashboard tab: revenue, profit, hours-criterion progress, open invoices and how much to set aside for tax.",
 "Werkt in": "Works in",
 "Microsoft Excel (2016+/365), Google Spreadsheets (Bestand → Importeren), LibreOffice Calc en Apple Numbers. Geen macro's.":
   "Microsoft Excel (2016+/365), Google Sheets (File → Import), LibreOffice Calc and Apple Numbers. No macros.",
 "Belangrijk": "Important",
 "Dit is een hulpmiddel voor je eigen administratie, geen fiscaal advies en geen aangifteprogramma. De belastingreservering is een schatting (alleen inkomen uit één eenmanszaak, onder de AOW-leeftijd, zonder partnerverdeling of andere aftrekposten dan de KIA). Controleer bedragen in Mijn Belastingdienst of met een adviseur. Tarieven staan in Instellingen, met bron en status (definitief/voorlopig); je kunt ze zelf aanpassen.":
   "This is a tool for your own bookkeeping — not tax advice and not tax-filing software. The tax reserve is an estimate (income from one sole proprietorship only, below Dutch state-pension (AOW) age, no partner allocation or deductions other than KIA; the 30% ruling does not apply to self-employment income). Check amounts in Mijn Belastingdienst or with an adviser. All rates are in Settings with source and status (final/provisional) and can be edited.",
 "Versie 2027.1. Updates van deze editie zijn gratis: de nieuwste versie en wat er veranderd is staan op boekfris.pages.dev/update. Hulp of een fout gevonden? Mail support (adres op de productpagina).":
   "Version 2027.1. Updates of this edition are free: the latest version and what changed are at boekfris.pages.dev/update. Questions or found an error? Email support (address on the product page).",
 "Gratis Lite-editie: facturen maken en je uren (urencriterium 1.225) bijhouden.": "Free Lite edition: make invoices and track your hours (1,225-hour criterion).",
 # settings
 "Instellingen": "Settings", "Bedrijfsnaam": "Business name", "Naam": "Name", "Adres": "Address", "Postcode en plaats": "Postcode and city",
 "KvK-nummer": "KVK number (Chamber of Commerce)", "Btw-identificatienummer": "VAT ID (btw-id)", "IBAN": "IBAN", "E-mail": "Email", "Telefoon": "Phone",
 "Betaaltermijn (dagen)": "Payment term (days)", "Boekjaar": "Tax year", "Startersaftrek van toepassing? (Ja/Nee)": "Starter's deduction applies? (Yes/No)",
 "Kleineondernemersregeling (KOR)? (Ja/Nee)": "Small business scheme (KOR)? (Yes/No)", "Verwachte jaarwinst (optioneel; leeg = automatisch)": "Expected annual profit (optional; empty = automatic)",
 "Urencriterium halen? (Auto/Ja/Nee)": "Meet the hours criterion? (Auto/Yes/No)", "Jouw Bedrijf": "Your Business",
 "Fiscale parameters (onder AOW-leeftijd)": "Tax parameters (below state-pension age)", "Parameter": "Parameter", "Gebruikt": "Used", "Toelichting": "Note",
 "Box 1 schijf 1 t/m": "Box 1 bracket 1 up to", "Box 1 tarief schijf 1": "Box 1 rate bracket 1", "Box 1 schijf 2 t/m": "Box 1 bracket 2 up to",
 "Box 1 tarief schijf 2": "Box 1 rate bracket 2", "Box 1 tarief schijf 3": "Box 1 rate bracket 3", "Tarief inclusief premies volksverzekeringen": "Rate includes national insurance contributions",
 "Algemene heffingskorting max": "General tax credit (AHK) max", "AHK afbouw vanaf": "AHK phase-out from", "AHK afbouwpercentage": "AHK phase-out rate",
 "Arbeidskorting grens 1": "Labour tax credit band 1", "Arbeidskorting % tot grens 1": "Labour tax credit % up to band 1", "Arbeidskorting grens 2": "Labour tax credit band 2",
 "Arbeidskorting bij grens 1": "Labour tax credit at band 1", "Arbeidskorting % grens 1–2": "Labour tax credit % band 1–2", "Arbeidskorting grens 3 (afbouw vanaf)": "Labour tax credit band 3 (phase-out from)",
 "Arbeidskorting bij grens 2": "Labour tax credit at band 2", "Arbeidskorting % grens 2–3": "Labour tax credit % band 2–3", "Arbeidskorting maximum": "Labour tax credit maximum",
 "Arbeidskorting afbouw %": "Labour tax credit phase-out %", "Zelfstandigenaftrek": "Self-employed deduction (zelfstandigenaftrek)", "Alleen als je het urencriterium haalt": "Only if you meet the hours criterion",
 "Startersaftrek": "Starter's deduction (startersaftrek)", "2027: € 10 volgens Belastingplan 2027": "2027: € 10 under the 2027 Tax Plan", "MKB-winstvrijstelling": "SME profit exemption (MKB-winstvrijstelling)",
 "Bijdrage Zvw (ondernemer)": "Health insurance contribution (Zvw)", "Maximumbijdrage-inkomen Zvw": "Zvw maximum income", "Kilometeraftrek privé-auto per km": "Mileage deduction private car per km",
 "KOR omzetgrens": "KOR revenue threshold", "Urencriterium (uren per jaar)": "Hours criterion (hours per year)", "KIA: minimaal investeren": "KIA: minimum investment",
 "Per bedrijfsmiddel minimaal € 450": "Each asset at least € 450", "KIA: 28% tot en met": "KIA: 28% up to", "KIA: percentage": "KIA: percentage", "KIA: vast bedrag": "KIA: fixed amount",
 "KIA: vast bedrag tot en met": "KIA: fixed amount up to", "KIA: afbouw %": "KIA: phase-out %", "KIA: geen aftrek boven": "KIA: no deduction above",
 "2027: tabel nog niet gepubliceerd, 2026-tabel gebruikt": "2027: table not yet published, 2026 table used", "Wettelijke rente consumenten": "Statutory interest (consumers)",
 "Wijzigt per half jaar": "Changes every six months", "Wettelijke handelsrente": "Statutory commercial interest", "Status 2026": "Status 2026", "Status 2027": "Status 2027", "definitief": "final",
 "voorlopig (voorlopige aanslag 2027; Belastingplan 2027 nog niet door Eerste Kamer bij controle); KIA-tabel 2027 nog niet gepubliceerd (tabel 2026 gebruikt)":
   "provisional (2027 provisional assessment; 2027 Tax Plan not yet passed by the Senate when checked); 2027 KIA table not yet published (2026 table used)",
 "Bronnen: belastingdienst.nl (tarieven, heffingskortingen, Zvw), Belastingplan 2027. Gecontroleerd 6-12-2026.": "Sources: belastingdienst.nl (rates, tax credits, Zvw), 2027 Tax Plan. Checked 6 Dec 2026.",
 # lists
 "Btw-soort verkoop": "Sales VAT type", "Tarief": "Rate", "Btw kosten": "Expense VAT", "Categorie": "Category", "Soort uren": "Hour type", "Ja/Nee": "Yes/No", "Ja": "Yes", "Nee": "No",
 "Hoog 21%": "Standard 21%", "Laag 9%": "Reduced 9%", "0% / niet in NL (1e)": "0% / not taxed in NL (1e)", "Verlegd NL (1e)": "Reverse charge NL (1e)",
 "EU-dienst B2B (3b)": "EU service B2B (3b)", "Geen btw (KOR)": "No VAT (KOR)", "0% / geen": "0% / none", "Verlegd*": "Reverse charge*", "EU-dienst*": "EU service*",
 "Software & abonnementen": "Software & subscriptions", "Hardware (<€450)": "Hardware (<€450)", "Investering (≥€450)": "Asset (≥€450)", "Telefoon & internet": "Phone & internet",
 "Kantoor & werkplek": "Office & workspace", "Reiskosten OV": "Public transport", "Auto (zakelijk)": "Car (business)", "Opleiding & boeken": "Training & books",
 "Marketing & website": "Marketing & website", "Verzekeringen": "Insurance", "Bankkosten": "Bank charges", "Advies & boekhouding": "Advice & accounting", "Representatie": "Entertainment (representatie)",
 "Overig": "Other", "Declarabel": "Billable", "Administratie": "Administration", "Acquisitie": "Acquisition", "Scholing": "Training", "Overig indirect": "Other indirect",
 # invoices
 "Factuurnr": "Invoice no.", "Datum": "Date", "Klant": "Client", "Klantadres": "Client address", "Omschrijving": "Description", "Aantal": "Qty", "Prijs p/st (excl.)": "Unit price (excl.)",
 "Bedrag excl.": "Amount excl.", "Btw-soort": "VAT type", "Btw": "VAT", "Totaal incl.": "Total incl.", "Vervaldatum": "Due date", "Betaald op": "Paid on", "Status": "Status",
 "Jaar": "Year", "Kwartaal": "Quarter", "Maand": "Month", "hulp": "helper", "Betaald": "Paid", "Te laat": "Overdue", "Open": "Open",
 "Factuurnummer:": "Invoice number:", "← typ hier het nummer": "← type the number here", "Factuur aan": "Bill to", "Factuurdatum:": "Invoice date:", "Vervaldatum:": "Due date:",
 "Prijs": "Price", "Btw-bedrag": "VAT amount", "Subtotaal": "Subtotal", "Totaal": "Total", "KvK ": "KVK ", "Btw-id ": "VAT ID ", "Factuur": "Invoice",
 "Leverings-/prestatiedatum gelijk aan factuurdatum, tenzij anders vermeld in de omschrijving.": "Date of supply equals the invoice date unless stated otherwise in the description.",
 "Graag binnen ": "Please pay within ", " dagen overmaken op ": " days to ", " o.v.v. factuurnummer ": " quoting invoice number ",
 "Btw verlegd. Btw-nummer afnemer: ____________": "VAT reverse-charged (btw verlegd). Customer VAT number: ____________",
 "Vrijgesteld van btw op grond van de kleineondernemersregeling.": "Exempt from VAT under the small business scheme (kleineondernemersregeling).",
 # expenses
 "Leverancier": "Supplier", "Bedrag incl.": "Amount incl.", "Btw-tarief": "VAT rate", "Zakelijk %": "Business %", "Aftrekbaar excl.": "Deductible excl.", "Btw terug": "VAT reclaim",
 "Let op": "Note", "Btw terug; afschrijven via tabblad Investeringen": "Reclaim VAT; depreciate via the Assets tab", "Mogelijk afschrijven: kies categorie Investering": "Probably an asset: choose category Asset",
 "Representatie: aftrek beperkt": "Entertainment: deduction limited",
 # hours / mileage
 "Klant / project": "Client / project", "Activiteit": "Activity", "Uren": "Hours", "Soort": "Type", "Van": "From", "Naar": "To", "Doel / klant": "Purpose / client", "Km": "Km", "Aftrek": "Deduction",
 "Alleen voor een privé-auto die je zakelijk gebruikt. Auto van de zaak? Dan kosten in tabblad Kosten.": "Only for a private car used for business. Company car? Then record costs in Expenses.",
 # assets
 "Aanschafdatum": "Purchase date", "Bedrag excl. btw": "Amount excl. VAT", "Restwaarde": "Residual value", "Jaren afschrijven": "Years to depreciate", "Telt mee voor KIA": "Counts for KIA",
 "Afgeschreven vóór boekjaar": "Depreciated before tax year", "Afschrijving boekjaar": "Depreciation tax year", "Boekwaarde eind boekjaar": "Book value end of year",
 "Bedrijfsmiddelen vanaf € 450 excl. btw schrijf je af (max. 20% per jaar). Btw op de aankoop vraag je wél direct terug via tabblad Kosten (categorie Investering).":
   "Assets from € 450 excl. VAT are depreciated (max. 20% per year). Reclaim the purchase VAT immediately via the Expenses tab (category Asset).",
 "Totaal afschrijving": "Total depreciation", "Investeringen KIA": "Investments for KIA", "Onder € 450: gewoon als kosten boeken": "Under € 450: book as an expense",
 "Minimaal 5 jaar (max. 20% per jaar)": "At least 5 years (max. 20% per year)", "Restwaarde hoger dan aanschaf": "Residual value above purchase price",
 # reminder
 "Betalingsherinnering & aanmaning": "Payment reminder & demand letter", "Factuurnummer": "Invoice number", "Klant is een": "Client is a", "Soort brief": "Letter type", "Datum brief": "Letter date",
 "Bedrijf": "Business", "Consument": "Consumer", "Bedrijf,Consument": "Business,Consumer", "Herinnering": "Reminder", "Aanmaning": "Demand", "Laatste aanmaning": "Final demand",
 "Herinnering,Aanmaning,Laatste aanmaning": "Reminder,Demand,Final demand", "Openstaand bedrag (incl. btw)": "Outstanding amount (incl. VAT)", "Dagen te laat": "Days overdue",
 "Wettelijke rente per jaar": "Statutory interest per year", "Wettelijke rente tot briefdatum": "Statutory interest to letter date", "Incassokosten (wettelijke staffel)": "Collection costs (statutory scale)",
 "Mag je incassokosten nu rekenen?": "Can you charge collection costs now?", "Nee, nog niet te laat": "No, not overdue yet",
 "Ja (bedrijf: vanaf de dag na de vervaldatum, tenzij anders afgesproken)": "Yes (business client: from the day after the due date, unless agreed otherwise)",
 "Ja, als de eerdere aanmaning een 14-dagenbrief was": "Yes, if the previous demand was a 14-day letter", "Nog niet: stuur eerst de aanmaning (14-dagenbrief)": "Not yet: first send the demand (14-day letter)",
 "Brieftekst (kopieer naar je e-mail)": "Letter text (copy into your email)", "Typ hierboven een factuurnummer.": "Type an invoice number above.",
 "Beste ": "Dear ", "Volgens onze administratie staat factuur ": "According to our records, invoice ", " van ": " for ", " nog open. De vervaldatum was ": " is still outstanding. The due date was ",
 ". Waarschijnlijk is dit aan je aandacht ontsnapt. Wil je het bedrag binnen 7 dagen overmaken op ": ". This has probably slipped your attention. Could you transfer the amount within 7 days to ",
 " o.v.v. ": " quoting ", "? Is de betaling al onderweg, dan kun je deze herinnering negeren.": "? If payment is already on its way, please ignore this reminder.",
 "Met vriendelijke groet,": "Kind regards,", "Factuur ": "Invoice ",
 " is ondanks onze herinnering nog niet betaald. Wij geven je de gelegenheid het bedrag binnen 14 dagen na ontvangst van deze brief te betalen, op ":
   " has not been paid despite our reminder. You have 14 days from receipt of this letter to pay the amount, to ",
 ". Betaal je niet binnen deze termijn, dan zijn wij genoodzaakt incassokosten in rekening te brengen van ": ". If you do not pay within this period, we will charge collection costs of ",
 ", vermeerderd met de wettelijke rente.": ", plus statutory interest.", "Geachte heer/mevrouw,": "Dear Sir or Madam,", " is ": " is ",
 " dagen na de vervaldatum nog niet voldaan. Wij verzoeken u het openstaande bedrag, vermeerderd met de wettelijke handelsrente (": " days past the due date and still unpaid. We ask you to pay the outstanding amount plus statutory commercial interest (",
 ") en buitengerechtelijke incassokosten (": ") and extrajudicial collection costs (", "), totaal ": "), total ", ", binnen 7 dagen over te maken op ": ", within 7 days to ",
 "Staffel: Besluit vergoeding voor buitengerechtelijke incassokosten (15% over de eerste € 2.500, min. € 40, max. € 6.775). Consumenten: incassokosten pas na een 14-dagenbrief die aan de wettelijke eisen voldoet. Rente: Rijksoverheid, wettelijke rente. Geen juridisch advies; bij twijfel: Juridisch Loket.":
   "Scale: Dutch Decree on extrajudicial collection costs (15% of the first € 2,500, min. € 40, max. € 6,775). Consumers: collection costs only after a compliant 14-day letter. Interest: Rijksoverheid, statutory interest. Not legal advice; if in doubt: Juridisch Loket.",
 # VAT return
 "Btw-aangifte per kwartaal": "Dutch VAT return per quarter", "Boekjaar ": "Tax year ", "  —  KOR actief: je doet geen btw-aangifte (tenzij de Belastingdienst anders aangeeft)": "  —  KOR active: no VAT return needed (unless the tax office says otherwise)",
 "Rubriek": "Box (rubriek)", "K1 omzet": "Q1 sales", "K1 btw": "Q1 VAT", "K2 omzet": "Q2 sales", "K2 btw": "Q2 VAT", "K3 omzet": "Q3 sales", "K3 btw": "Q3 VAT", "K4 omzet": "Q4 sales", "K4 btw": "Q4 VAT",
 "1a Leveringen/diensten belast met hoog tarief": "1a Supplies/services at the standard rate", "1b Leveringen/diensten belast met laag tarief": "1b Supplies/services at the reduced rate",
 "1e Belast met 0% of niet bij u belast (incl. verlegd NL)": "1e Taxed at 0% or not taxed with you (incl. NL reverse charge)", "   waarvan verlegd binnen NL": "   of which reverse-charged within NL",
 "3b Diensten naar landen binnen de EU (B2B)": "3b Services to other EU countries (B2B)", "5a Verschuldigde btw (1a + 1b)": "5a VAT due (1a + 1b)", "5b Voorbelasting (btw op je kosten)": "5b Input VAT (VAT on your expenses)",
 "Te betalen (+) / terug te vragen (–)": "To pay (+) / to reclaim (–)", "Uiterlijk aangeven en betalen": "File and pay by",
 "Niet meegenomen: btw op diensten/goederen uit het buitenland (rubriek 2a, 4a, 4b), privégebruik (1d), suppletie en de ICP-opgave. Verkoop je diensten aan EU-ondernemers (3b), dan moet je ook een ICP-opgave doen.":
   "Not included: VAT on services/goods from abroad (boxes 2a, 4a, 4b), private use (1d), corrections (suppletie) and the EC Sales List (ICP-opgave). If you sell services to EU businesses (3b), you must also file the EC Sales List.",
 # tax reserve
 "Hoeveel moet ik opzij zetten?": "How much should I set aside?", "Schatting inkomstenbelasting + bijdrage Zvw over je winst uit onderneming. Geen aangifte, geen advies.":
   "Estimate of Dutch income tax + Zvw contribution on your business profit. Not a tax return, not advice.",
 "Omzet excl. btw (boekjaar, tot nu toe)": "Revenue excl. VAT (tax year, to date)", "Uit tabblad Facturen": "From the Invoices tab", "Kosten aftrekbaar (tot nu toe)": "Deductible expenses (to date)",
 "Uit tabblad Kosten (investeringen niet: die worden afgeschreven)": "From the Expenses tab (not assets: those are depreciated)", "Kilometeraftrek (tot nu toe)": "Mileage deduction (to date)",
 "Uit tabblad Kilometers": "From the Mileage tab", "Afschrijvingen (heel boekjaar)": "Depreciation (full tax year)", "Uit tabblad Investeringen": "From the Assets tab",
 "Maanden verstreken in boekjaar": "Months elapsed in tax year", "Lopend jaar: huidige maand; anders laatste maand met gegevens": "Current year: this month; otherwise last month with data",
 "Winst tot nu toe": "Profit to date", "Afschrijving naar rato": "Depreciation pro rata", "Verwachte jaarwinst": "Expected annual profit", "Jouw invoer in Instellingen, anders doorgetrokken": "Your Settings input, otherwise extrapolated",
 "Kleinschaligheidsinvesteringsaftrek (KIA)": "Small-scale investment deduction (KIA)", "Over investeringen ≥ € 450 in het boekjaar": "On assets ≥ € 450 bought in the tax year",
 "Winst na investeringsaftrek": "Profit after investment deduction", "Uren tot nu toe": "Hours to date", "Uit tabblad Uren": "From the Hours tab", "Verwachte uren op jaarbasis": "Expected hours for the year",
 "Urencriterium gehaald?": "Hours criterion met?", "Auto = op basis van verwachte uren": "Auto = based on expected hours", "Winst na ondernemersaftrek": "Profit after entrepreneur deductions",
 "Belastbare winst (box 1)": "Taxable profit (box 1)", "Inkomstenbelasting box 1 (bruto)": "Income tax box 1 (gross)", "Algemene heffingskorting": "General tax credit", "Aanname: geen ander inkomen": "Assumes no other income",
 "Arbeidskorting": "Labour tax credit", "Inkomstenbelasting na kortingen": "Income tax after credits", "Inkomensafhankelijke bijdrage Zvw": "Income-related Zvw contribution",
 "Totaal te reserveren voor het jaar (schatting)": "Total to set aside for the year (estimate)", "Effectief % van verwachte winst": "Effective % of expected profit",
 "Nu al opzij zetten (naar rato)": "Set aside by now (pro rata)", "Schatting voor de verstreken maanden": "Estimate for the months elapsed",
 "Let op: heffingskortingen worden in de praktijk deels via je partner of loon verrekend. Heb je naast je onderneming een baan, dan valt je reservering hoger uit dan hier berekend. Vraag bij twijfel een voorlopige aanslag aan in Mijn Belastingdienst.":
   "Note: tax credits are partly used via a partner or salary in practice. If you also have a job, your reserve will be higher than calculated here. If in doubt, request a provisional assessment (voorlopige aanslag) in Mijn Belastingdienst.",
 # dashboard
 "Dashboard ": "Dashboard ", "Omzet excl. btw": "Revenue excl. VAT", "Openstaand (incl. btw)": "Outstanding (incl. VAT)", "Waarvan te laat": "Of which overdue", "Uren dit jaar": "Hours this year",
 "Urencriterium voortgang": "Hours criterion progress", "Volgend factuurnummer (suggestie)": "Next invoice number (suggestion)", "Kosten (aftrekbaar)": "Expenses (deductible)",
 "Reserveer nu voor IB + Zvw": "Set aside now for income tax + Zvw", "Btw te betalen dit jaar (som)": "VAT payable this year (sum)", "KOR-check": "KOR check", "OK": "OK",
 "Omzet boven KOR-grens": "Revenue above KOR threshold", "Let op: bijna KOR-grens": "Note: close to KOR threshold", "Omzet": "Revenue", "Kosten": "Expenses", "Winst": "Profit",
 "Omzet en kosten per maand": "Revenue and expenses per month", "Omzet per maand": "Revenue per month",
 "jan": "Jan", "feb": "Feb", "mrt": "Mar", "apr": "Apr", "mei": "May", "jun": "Jun", "jul": "Jul", "aug": "Aug", "sep": "Sep", "okt": "Oct", "nov": "Nov", "dec": "Dec",
 "Auto": "Auto", "Auto,Ja,Nee": "Auto,Yes,No", "2026,2027": "2026,2027",
 # demo data
 "Voorbeeld Ontwerp (fictief)": "Example Design (fictitious)", "Ontwerpwerk": "Design work", "Drukwerk (boek)": "Printing (book)", "Werkzaamheden": "Work",
 "Creative Cloud": "Creative Cloud", "Mobiel": "Mobile", "Reizen": "Travel", "Zakelijke rekening": "Business account", "Laptop": "Laptop", "Camera (2025)": "Camera (2025)",
 "Bureau + stoel": "Desk + chair", "Klantbezoek Studio Noord": "Client visit Studio Noord", "Gemeente Voorbeeld": "Municipality Example", "Bakkerij De Korst": "Bakery De Korst",
 "Voorbeeldlaan 1": "Example Lane 1", "1234 AB Voorbeeldstad": "1234 AB Example City",
}
KEEP = re.compile(r"^[\d\s€%.,:;/()\-–+*=<>≥_#'\"→←|]*$")  # numbers/symbols need no translation
PASS = {"Start", "Dashboard", "Utrecht", "Amsterdam", "Adobe", "KPN", "NS", "Bank", "Apple", "Studio Noord B.V.", "Acme GmbH", "Sam de Vries", "IBAN", "Hauptstr. 1, 10115 Berlin", "Kade 12, 1013 AA Amsterdam", "Plein 1, 3500 AA Utrecht", "Dorpsstraat 4, 5611 AB Eindhoven", "info@voorbeeld.invalid"}


def _tr(s, missing):
    if s in T:
        return T[s]
    if KEEP.match(s) or s in PASS or re.match(r"^\d{4}-\d{3}$", s) or "@" in s or re.match(r"^(NL|00)", s) or "," in s and re.search(r"\d{4} [A-Z]{2} ", s):
        return s
    missing.add(s)
    return s


def _sheet_refs(f):
    for nl, en in sorted(SHEETS.items(), key=lambda x: -len(x[0])):
        f = re.sub(rf"'{re.escape(nl)}'!", (f"'{en}'!" if " " in en else f"{en}!"), f)
        f = re.sub(rf"(?<![\w'])({re.escape(nl)})!", (f"'{en}'!" if " " in en else f"{en}!"), f)
    return f


def _formula(f, missing):
    f = re.sub(r'"((?:[^"]|"")*)"', lambda m: '"' + (_tr(m.group(1), missing) if re.search(r"[A-Za-z]{2}", m.group(1)) else m.group(1)) + '"', f)
    return _sheet_refs(f)


def translate_wb(wb):
    missing = set()
    for ws in wb.worksheets:
        for row in ws.iter_rows():
            for c in row:
                if isinstance(c.value, str):
                    c.value = _formula(c.value, missing) if c.value.startswith("=") else _tr(c.value, missing)
        for dv in ws.data_validations.dataValidation:
            if dv.formula1:
                dv.formula1 = _formula(dv.formula1, missing)
        for cf in ws.conditional_formatting:
            for rule in cf.rules:
                rule.formula = [_formula(x, missing) for x in (rule.formula or [])]
        if ws.print_area:
            pass
    for nm, dn in list(wb.defined_names.items()):
        dn.attr_text = _sheet_refs(dn.attr_text)
    for ws in wb.worksheets:
        ws.title = SHEETS.get(ws.title, ws.title)
    if missing:
        raise SystemExit("Untranslated Dutch text:\n" + "\n".join(sorted(missing)))
    return wb
