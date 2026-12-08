// Renders Etsy listing images (2000x1500, 4:3) for every listing from real workbook screenshots.
//   NODE_PATH=$(npm root -g) node make_images.mjs      -> sales/etsy/<listing>/NN-*.jpg
import { createRequire } from "module";
const { chromium } = createRequire(import.meta.url)("playwright");
import { mkdirSync, rmSync, readFileSync } from "fs";
import { dirname, resolve } from "path";
import { fileURLToPath } from "url";

const HERE = dirname(fileURLToPath(import.meta.url));
const IMG = resolve(HERE, "../../site/assets/img");
const LOGO = resolve(HERE, "../../site/assets/logo.svg");
const data = (f, t) => `data:${t};base64,` + readFileSync(f).toString("base64");
const u = (p) => data(resolve(IMG, p), "image/png");
const LOGO_URI = data(LOGO, "image/svg+xml");

const NL_INFO = { works: "Werkt in Excel · Google Spreadsheets · LibreOffice · Numbers", get: "Je krijgt: een leeg bestand + een voorbeeldbestand met fictieve gegevens", note: "Instant download · eenmalig · geen abonnement · geen macro's", disc: "Hulpmiddel voor je eigen administratie, geen fiscaal advies. Tarieven gecontroleerd op belastingdienst.nl." };
const EN_INFO = { works: "Works in Excel · Google Sheets · LibreOffice · Numbers", get: "You get: an empty file + an example file with fictitious data", note: "Instant download · one-off · no subscription · no macros", disc: "A tool for your own bookkeeping, not tax advice. Rates checked on belastingdienst.nl." };

const L = {
  "nl-2027": {
    info: NL_INFO, tag: "Editie 2027", title: "Zzp-administratie in één Excel&#8209;bestand",
    sub: "Facturen · uren & urencriterium · kosten · kilometers · investeringen · btw-aangifte · belasting reserveren",
    hero: "dashboard.png",
    feats: ["Facturen met automatische btw + printbare factuur", "Urenregistratie met teller naar 1.225 uur", "Kosten: btw en aftrek automatisch gesplitst", "Kilometers met € 0,25 aftrek per km", "Investeringen: afschrijving + KIA", "Betalingsherinnering met wettelijke rente", "Btw-aangifte per kwartaal per rubriek", "Hoeveel belasting reserveren (IB + Zvw 2027)"],
    shots: [["factuur.png", "Je factuur staat direct klaar"], ["btw-aangifte.png", "Btw-aangifte: de bedragen per rubriek, per kwartaal"], ["belasting-reserveren.png", "Weet wat je opzij moet zetten voor de inkomstenbelasting"], ["investeringen.png", "Investeringen: afschrijving en KIA rekenen zichzelf uit"], ["herinnering.png", "Herinnering of aanmaning met rente en incassokosten"]],
  },
  "cashflow": {
    info: NL_INFO, tag: "Cashflowplanner", title: "12 maanden vooruit: kun je alles betalen?",
    sub: "Omzet · kosten · privé-opnames · btw per kwartaal · voorlopige aanslag · buffer",
    hero: "cashflow.png",
    feats: ["Eindsaldo per maand, 12 maanden vooruit", "Btw-betaling automatisch na elk kwartaal", "Klanten die later betalen: instelbaar", "Voorlopige aanslag en investeringen erin", "Rood = onder je buffer", "Laagste punt in één oogopslag"],
    shots: [["cashflow.png", "Zie op tijd aankomen wanneer het krap wordt"]],
  },
  "bundel": {
    info: NL_INFO, tag: "Bundel · € 9 voordeel", title: "Administratie 2027 + Cashflowplanner",
    sub: "Je hele zzp-administratie én je cashflow in orde — twee Excel-bestanden",
    hero: "dashboard.png",
    feats: ["Alles uit de Zzp-administratie 2027", "Plus de Cashflowplanner (12 maanden)", "Facturen, uren, kosten, kilometers", "Btw-aangifte en belasting reserveren", "Investeringen en herinneringen", "Btw-betalingen vooruit gepland"],
    shots: [["cashflow.png", "Cashflowplanner: 12 maanden vooruit"], ["btw-aangifte.png", "Btw-aangifte per kwartaal"], ["belasting-reserveren.png", "Belasting reserveren"]],
  },
  "ib-2026": {
    info: NL_INFO, tag: "Aangifte 2026 · voor 1 mei 2027", title: "IB-aangifte 2026 invullen als zzp'er",
    sub: "Van je administratie naar de bedragen per onderdeel van je aangifte inkomstenbelasting",
    hero: "ib-invoer.png",
    feats: ["Winst-en-verliesrekening in de volgorde van de aangifte", "Balans + controle: sluit je winst aan?", "KIA berekend over je investeringen", "Zelfstandigen- en startersaftrek, met urencriterium", "Mkb-winstvrijstelling 12,7%", "Eten/drinken: drempel of 80%, automatisch gunstigst", "Schatting: bijbetalen of terugkrijgen", "Tarieven 2026 met officiële bron"],
    shots: [["ib-aangifte.png", "De bedragen voor je aangifte, op een rij"], ["ib-invoer.png", "Invullen met uitleg waar je elk bedrag vindt"]],
  },
  "en-2027": {
    info: EN_INFO, tag: "2027 edition · English", title: "Dutch freelancer (ZZP) bookkeeping in English",
    sub: "Invoices · hours & 1,225-hour criterion · expenses · mileage · assets · Dutch VAT return · income-tax reserve",
    hero: "en/dashboard.png",
    feats: ["Invoices with Dutch VAT, printable", "Hours with the 1,225-hour counter", "Expenses: VAT split automatically", "Mileage at € 0.25 per km", "Assets: depreciation + KIA", "Payment reminders with statutory interest", "Dutch VAT return per quarter (box 1a…5b)", "Income tax + Zvw reserve, 2027 rates"],
    shots: [["en/factuur.png", "Your invoice, ready in seconds"], ["en/btw-aangifte.png", "Dutch VAT return: the amount per box, per quarter"], ["en/belasting-reserveren.png", "Know what to set aside for Dutch income tax"], ["en/herinnering.png", "Reminder letters with Dutch statutory interest"]],
  },
};

const CSS = `*{box-sizing:border-box}body{margin:0;width:2000px;height:1500px;font-family:"Segoe UI",Roboto,"DejaVu Sans",Arial,sans-serif;color:#1F2A37;overflow:hidden}
.g{background:linear-gradient(135deg,#0F766E,#115E59);color:#fff}.m{background:#F0FDFA}
.logo{display:flex;align-items:center;gap:22px;font-size:56px;font-weight:800}.logo img{width:96px;height:96px;border-radius:22px}
h1{font-size:104px;line-height:1.02;letter-spacing:-.02em;margin:60px 0 34px}h2{font-size:78px;margin:0 0 50px;letter-spacing:-.01em}
.tag{display:inline-block;background:#F59E0B;color:#1F2A37;font-weight:800;padding:18px 34px;border-radius:999px;font-size:42px}
.sub{font-size:44px;line-height:1.4;opacity:.95}.note{font-size:36px;opacity:.9;margin-top:40px}
.shot{background:#fff;border-radius:26px;padding:18px;box-shadow:0 40px 90px rgba(0,0,0,.3)}.shot img{display:block;width:100%}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:34px 60px}.f{font-size:46px;line-height:1.3;padding-left:70px;position:relative}
.f:before{content:"";position:absolute;left:0;top:12px;width:40px;height:40px;border-radius:50%;background:#0F766E}
.f:after{content:"";position:absolute;left:13px;top:19px;width:10px;height:20px;border:solid #fff;border-width:0 6px 6px 0;transform:rotate(45deg)}`;

function hero(l) {
  return `<body class="g"><div style="position:absolute;left:120px;top:150px;width:900px;z-index:2">
  <div class="logo"><img src="${LOGO_URI}">Boekfris</div><h1>${l.title}</h1><div class="sub">${l.sub}</div>
  <div style="margin-top:56px"><span class="tag">${l.tag}</span></div><div class="note">${l.info.note}</div></div>
  <div class="shot" style="position:absolute;right:-160px;top:210px;width:1120px;transform:rotate(-2deg)"><img src="${u(l.hero)}"></div></body>`;
}
function feats(l) {
  return `<body class="m"><div style="padding:150px 140px"><div class="logo" style="color:#0F766E">
  <img src="${LOGO_URI}">Boekfris</div><h2 style="margin-top:70px">${l.info === EN_INFO ? "What's inside" : "Wat zit erin"}</h2>
  <div class="grid">${l.feats.map((f) => `<div class="f">${f}</div>`).join("")}</div></div></body>`;
}
function size(p) { const b = readFileSync(resolve(IMG, p)); return [b.readUInt32BE(16), b.readUInt32BE(20)]; }  // PNG header
function shot([img, cap]) {
  const [w, h] = size(img), k = Math.min(1720 / w, 1040 / h);
  return `<body class="m"><div style="padding:110px 120px 0;text-align:center"><h2>${cap}</h2></div>
  <div style="position:absolute;left:120px;right:120px;top:300px;bottom:90px;display:flex;align-items:center;justify-content:center">
  <div class="shot" style="max-width:100%;max-height:100%"><img src="${u(img)}" style="width:${Math.round(w * k)}px;height:${Math.round(h * k)}px"></div></div></body>`;
}
function info(l) {
  return `<body class="g"><div style="height:1500px;padding:0 160px;display:flex;flex-direction:column;justify-content:center"><div class="logo"><img src="${LOGO_URI}">Boekfris</div>
  <h2 style="margin-top:90px;font-size:70px">${l.info.works}</h2><div class="sub" style="margin-bottom:40px">${l.info.get}</div>
  <div class="sub">${l.info.note}</div><div class="note" style="margin-top:120px;font-size:34px">${l.info.disc}</div></div></body>`;
}

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 2000, height: 1500 } });
for (const [key, l] of Object.entries(L)) {
  const dir = resolve(HERE, key);
  rmSync(dir, { recursive: true, force: true });
  mkdirSync(dir, { recursive: true });
  const pages = [["01-hero", hero(l)], ["02-inhoud", feats(l)], ...l.shots.map((s, i) => [`0${i + 3}-${s[0].replace(/^en\//, "").replace(".png", "")}`, shot(s)]), [`0${l.shots.length + 3}-info`, info(l)]];
  for (const [name, body] of pages) {
    await page.setContent(`<!doctype html><html><head><meta charset="utf-8"><style>${CSS}</style></head>${body}</html>`, { waitUntil: "load" });
    await page.screenshot({ path: resolve(dir, name + ".jpg"), type: "jpeg", quality: 88 });
  }
  console.log(key, pages.length, "images");
}
await browser.close();
