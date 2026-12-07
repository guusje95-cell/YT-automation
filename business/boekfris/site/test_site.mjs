// Browser test of the built site: node test_site.mjs  (serves dist/ on :8765)
import { createRequire } from "module";
import { spawn } from "child_process";
import fs from "fs";
const require = createRequire(import.meta.url);
const { chromium, devices } = require("playwright");
const ref = JSON.parse(fs.readFileSync(process.argv[2] || "/dev/null", "utf8") || "{}");
const srv = spawn("python3", ["-m", "http.server", "8765", "-d", "dist"], { stdio: "ignore" });
await new Promise((r) => setTimeout(r, 800));
const B = "http://localhost:8765";
let fails = 0;
const ok = (c, m) => { console.log((c ? "PASS " : "FAIL ") + m); if (!c) fails++; };
const browser = await chromium.launch();
try {
  const ctx = await browser.newContext();
  const page = await ctx.newPage();
  const errors = [];
  page.on("pageerror", (e) => errors.push(e.message));
  page.on("console", (m) => { if (m.type() === "error" && !m.text().includes("favicon")) errors.push(m.text()); });
  // crawl
  const seen = new Set(), queue = ["/"];
  while (queue.length) {
    const u = queue.shift(); if (seen.has(u)) continue; seen.add(u);
    const resp = await page.goto(B + u);
    ok(resp.status() === 200, `GET ${u} ${resp.status()}`);
    const links = await page.$$eval("a[href], img[src], link[href], script[src]", (els) => els.map((e) => e.getAttribute("href") || e.getAttribute("src")));
    for (const l of links) if (l.startsWith("/") && !seen.has(l.split("#")[0])) {
      const p = l.split("#")[0] || "/";
      if (p.endsWith(".html") || p.endsWith("/")) queue.push(p);
      else { const r = await page.request.get(B + p); ok(r.status() === 200, `asset ${p}`); seen.add(p); }
    }
  }
  ok(errors.length === 0, "no console errors " + JSON.stringify(errors));
  ok(seen.has("/en/") && seen.has("/producten/") && seen.has("/tools/kia-berekenen.html"), "new pages reachable by links");
  const unresolved = [];
  for (const u of [...seen].filter((x) => x.endsWith(".html") || x.endsWith("/"))) {
    const html = await (await page.request.get(B + u)).text();
    if (/\{+[A-Z_]+\}+/.test(html)) unresolved.push(u);
  }
  ok(unresolved.length === 0, "no unresolved placeholders " + unresolved.join(","));
  // calculator vs python reference
  await page.goto(B + "/tools/belasting-reserveren.html");
  let n = 0, bad = 0;
  for (const [k, v] of Object.entries(ref)) {
    const [w, y, u, s] = k.split("_");
    const js = await page.evaluate(([w, y, u, s]) => window.BF.reserve(+w, y, u === "True", s === "True").totaal, [w, y, u, s]);
    n++; if (Math.abs(js - v) > 0.01) { bad++; console.log("  mismatch", k, js, v); }
  }
  ok(n > 0 && bad === 0, `JS reserve matches Python reference on ${n} cases`);
  const kiaRef = { 1000: 0, 5000: 1400, 100000: 20072, 200000: 14987.6, 400000: 0 };
  for (const [i, v] of Object.entries(kiaRef)) ok(Math.abs((await page.evaluate((i) => window.BF.kia(+i, "2026"), i)) - v) < 0.01, `KIA ${i} -> ${v}`);
  const incRef = { 100: 40, 2500: 375, 10000: 875, 10000000: 6775 };
  for (const [h, v] of Object.entries(incRef)) ok(Math.abs((await page.evaluate((h) => window.BF.incasso(+h), h)) - v) < 0.01, `incasso ${h} -> ${v}`);
  await page.fill("#winst", "60000");
  const txt = await page.textContent(".out");
  ok(/13\.953/.test(txt), "UI shows € 13.953 for 60.000 (2027): " + txt.slice(0, 60));
  await page.goto(B + "/tools/uurtarief-berekenen.html");
  const t = await page.textContent(".out .big");
  ok(/€ \d+,\d\d/.test(t), "uurtarief output " + t);
  await page.goto(B + "/tools/btw-berekenen.html");
  ok((await page.textContent(".out .big")).includes("121,00"), "btw 100 excl -> 121,00 incl");
  await page.goto(B + "/en/tax-reserve-calculator.html");
  ok((await page.textContent(".out")).includes("Set aside"), "English calculator output in English");
  await page.goto(B + "/tools/incassokosten-berekenen.html");
  ok((await page.textContent(".out .big")).includes("187,50"), "incasso 1250 -> 187,50");
  // mobile
  const m = await browser.newContext({ ...devices["iPhone 13"] });
  const mp = await m.newPage();
  for (const [u, f] of [["/", "home"], ["/tools/belasting-reserveren.html", "calc"]]) {
    await mp.goto(B + u);
    const overflow = await mp.evaluate(() => document.documentElement.scrollWidth > window.innerWidth + 1);
    ok(!overflow, `no horizontal overflow on mobile ${u}`);
    await mp.screenshot({ path: `/tmp/claude-0/s/344048260185/scratchpad/m-${f}.png`, fullPage: false });
  }
  await page.setViewportSize({ width: 1280, height: 900 });
  await page.goto(B + "/");
  await page.screenshot({ path: "/tmp/claude-0/s/344048260185/scratchpad/d-home.png", fullPage: true });
} finally { await browser.close(); srv.kill(); }
console.log(fails ? `${fails} FAIL` : "ALL PASS"); process.exit(fails ? 1 : 0);
