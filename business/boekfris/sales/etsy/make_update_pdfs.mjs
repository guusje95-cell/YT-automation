// Builds the Boekfris-updates.pdf delivered with each Etsy listing (it holds the private update link for that product).
//   NODE_PATH=$(npm root -g) node make_update_pdfs.mjs [outdir]
// Reads sales/etsy/update_links.json: {"nl": "...", "en": "...", "cashflow": "..."} (Gumroad products 7-9, unlisted).
// That file is git-ignored: the links must never be in a public repository, and PDFs are only committed while the repo is private.
import { createRequire } from "module";
import { readFileSync, mkdirSync } from "fs";
import { dirname, resolve } from "path";
import { fileURLToPath } from "url";
const { chromium } = createRequire(import.meta.url)("playwright");
const HERE = dirname(fileURLToPath(import.meta.url));
const links = JSON.parse(readFileSync(resolve(HERE, "update_links.json"), "utf8"));
for (const k of ["nl", "en", "cashflow"]) if (!/^https:\/\//.test(links[k] || "")) throw new Error(`update_links.json: missing ${k}`);
const OUT = resolve(process.argv[2] || resolve(HERE, "updates"));
mkdirSync(OUT, { recursive: true });

const NL = (items) => `<h1>Boekfris: updates en hulp</h1>
<p>Bedankt voor je aankoop! Updates van deze editie zijn <b>gratis</b>. Elke week controleren we de belastingcijfers op belastingdienst.nl. Is er een nieuwe versie, dan staat die altijd klaar via jouw link:</p>
${items.map(([t, u]) => `<p class="l"><b>${t}</b><br><a href="${u}">${u}</a></p>`).join("")}
<p>Wat er veranderd is: <b>boekfris.pages.dev/update</b></p>
<h2>Je gegevens overzetten (2 minuten)</h2>
<p>Open je oude en je nieuwe bestand. Kopieer per tabblad de gele cellen en plak ze in het nieuwe bestand met <i>Plakken speciaal → Waarden</i>.</p>
<h2>Hulp nodig?</h2><p>Stuur ons een bericht via Etsy. Deel deze link niet: hij is alleen voor kopers.</p>`;
const EN = (items) => `<h1>Boekfris: updates and help</h1>
<p>Thanks for your purchase! Updates of this edition are <b>free</b>. Every week we check the tax figures on belastingdienst.nl. Whenever there is a new version, it is waiting for you here:</p>
${items.map(([t, u]) => `<p class="l"><b>${t}</b><br><a href="${u}">${u}</a></p>`).join("")}
<p>What changed: <b>boekfris.pages.dev/update</b></p>
<h2>Moving your data (2 minutes)</h2>
<p>Open your old and your new file. Copy the yellow cells of each tab and paste them into the new file with <i>Paste special → Values</i>.</p>
<h2>Need help?</h2><p>Message us on Etsy. Please don't share this link: it is for buyers only.</p>`;
const docs = {
  "Boekfris-updates-nl": NL([["Zzp-administratie 2027", links.nl]]),
  "Boekfris-updates-cashflow": NL([["Cashflowplanner", links.cashflow]]),
  "Boekfris-updates-bundel": NL([["Zzp-administratie 2027", links.nl], ["Cashflowplanner", links.cashflow]]),
  "Boekfris-updates-en": EN([["Dutch freelancer admin 2027 (English)", links.en]]),
};
const CSS = `body{font-family:"Segoe UI",Roboto,"DejaVu Sans",Arial,sans-serif;color:#1F2A37;margin:48px;font-size:15px;line-height:1.5}
h1{color:#0F766E;font-size:26px}h2{font-size:18px;margin-top:28px}.l{background:#F0FDFA;border-left:4px solid #0F766E;padding:10px 14px}a{color:#0F766E;word-break:break-all}`;
const browser = await chromium.launch();
const page = await browser.newPage();
for (const [name, body] of Object.entries(docs)) {
  await page.setContent(`<!doctype html><html><head><meta charset="utf-8"><style>${CSS}</style></head><body>${body}</body></html>`);
  await page.pdf({ path: resolve(OUT, name + ".pdf"), format: "A4" });
}
await browser.close();
console.log("wrote", Object.keys(docs).length, "PDFs to", OUT);
