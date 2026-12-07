"""Static site builder for boekfris (no dependencies).

    python build.py               # preview build -> dist/ (TODO placeholders stay visible)
    python build.py --production  # refuses to build while config.json still has TODO values

Each page in src/ starts with:  <!--meta title="..." description="..."-->
"""
import json
import re
import shutil
import sys
from datetime import date
from pathlib import Path

HERE = Path(__file__).parent
SRC, DIST = HERE / "src", HERE / "dist"
cfg = json.loads((HERE / "config.json").read_text())
params = json.loads((HERE.parent / "product" / "params.json").read_text())["years"]

if "--production" in sys.argv:
    todo = [k for k, v in cfg.items() if v == "TODO"]
    if todo:
        sys.exit(f"Refusing production build; fill config.json: {todo}")

V = {k.upper(): str(v) for k, v in cfg.items() if not k.startswith("_")}
V["YEAR"] = str(date.today().year)

HEAD = """<!doctype html><html lang="{lang}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{description}">
<link rel="canonical" href="{{SITE_URL}}{url}"><link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<meta property="og:title" content="{title}"><meta property="og:description" content="{description}">
<meta property="og:type" content="website"><meta property="og:url" content="{{SITE_URL}}{url}">
<meta property="og:image" content="{{SITE_URL}}/assets/img/dashboard.png">
<link rel="stylesheet" href="/assets/style.css">{extra_head}</head><body>
<header class="top"><div class="wrap"><a class="brand" href="/"><img src="/assets/logo.svg" alt="">Boekfris</a>
{nav}</div></header>
<main>"""

NAV = {"nl": '<nav><a href="/tools/">Gratis tools</a><a class="hide-m" href="/producten/">Producten</a><a class="hide-m" href="/en/">EN</a><a class="btn small" href="/#prijs">Excel-pakket</a></nav>',
       "en": '<nav><a href="/en/tax-reserve-calculator.html">Tax calculator</a><a class="hide-m" href="/">NL</a><a class="btn small" href="/en/#pricing">Get the spreadsheet</a></nav>'}

FOOT_EN = """</main><footer><div class="wrap">
<p><b>Boekfris</b> — simple Dutch bookkeeping spreadsheets for freelancers. No subscription.</p>
<p><a href="/en/">English</a><a href="/en/tax-reserve-calculator.html">Tax calculator</a><a href="/contact.html">Contact</a><a href="/privacy.html">Privacy</a><a href="/voorwaarden.html">Terms (Dutch)</a></p>
<p>Boekfris is a trade name of {{OPERATOR_NAME}}, {{OPERATOR_CITY}} · KVK {{OPERATOR_KVK}}. General information, not tax advice. Figures checked on belastingdienst.nl (December 2026).</p>
</div></footer>{beacon}</body></html>"""

FOOT = """</main><footer><div class="wrap">
<p><b>Boekfris</b> — eenvoudige administratie voor zzp'ers. Geen abonnement.</p>
<p><a href="/tools/">Tools</a><a href="/producten/">Producten</a><a href="/artikelen/">Artikelen</a><a href="/en/">English</a><a href="/contact.html">Contact</a><a href="/privacy.html">Privacy</a><a href="/voorwaarden.html">Voorwaarden</a></p>
<p>Boekfris is een handelsnaam van {{OPERATOR_NAME}}, {{OPERATOR_CITY}} · KvK {{OPERATOR_KVK}}.
Informatie op deze site is algemeen en geen fiscaal advies. Bedragen gecontroleerd op belastingdienst.nl (december 2026).</p>
</div></footer>{beacon}</body></html>"""

PROMO = """<div class="promo"><b>Alles in één Excel-bestand:</b> facturen, uren (urencriterium), kosten, kilometers,
btw-aangifte per kwartaal en deze belastingreservering — automatisch uit je eigen cijfers.
Werkt in Excel, Google Spreadsheets, LibreOffice en Numbers. Eenmalig € {{PRICE_FULL}}, geen abonnement.
<p style="margin:14px 0 0"><a class="btn" href="/#prijs">Bekijk het Boekfris-pakket</a>
<a style="color:#fff;margin-left:12px" href="{{GUMROAD_LITE}}">of download gratis de Lite-versie</a></p></div>"""

BEACON = ('<script defer src="https://static.cloudflareinsights.com/beacon.min.js" '
          "data-cf-beacon='{{\"token\": \"%s\"}}'></script>" % cfg["cloudflare_beacon_token"]) if cfg.get("cloudflare_beacon_token") else ""


def sub(text):
    for k, v in V.items():
        text = text.replace("{{" + k + "}}", v).replace("{" + k + "}", v)  # str.format turns {{K}} into {K}
    return text


def main():
    if DIST.exists():
        shutil.rmtree(DIST)
    shutil.copytree(HERE / "assets", DIST / "assets")
    (DIST / "assets" / "params.js").write_text("window.BF_PARAMS=" + json.dumps(params) + ";")
    urls = []
    for src in sorted(SRC.rglob("*.html")):
        rel = src.relative_to(SRC)
        raw = src.read_text()
        m = re.match(r'<!--meta title="(.*?)" description="(.*?)"(.*?)-->\s*', raw, re.S)
        if not m:
            sys.exit(f"missing meta: {rel}")
        title, desc, rest = m.groups()
        body = raw[m.end():].replace("{{PROMO}}", PROMO)
        url = "/" + str(rel).replace("index.html", "")
        extra = ""
        if "calc" in rest:
            body += '<script src="/assets/params.js"></script><script src="/assets/calc.js"></script>'
        if "noindex" in rest:
            extra = '<meta name="robots" content="noindex">'
        else:
            urls.append(url)
        lang = "en" if " en" in rest or str(rel).startswith("en/") else "nl"
        html = (HEAD.format(title=title, description=desc, url=url, extra_head=extra, lang=lang, nav=NAV[lang]) + body
                + (FOOT_EN if lang == "en" else FOOT).format(beacon=BEACON))
        html = sub(html)
        out = DIST / rel
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(html)
    today = date.today().isoformat()
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    sm += [f"<url><loc>{cfg['site_url']}{u}</loc><lastmod>{today}</lastmod></url>" for u in urls]
    sm.append("</urlset>")
    (DIST / "sitemap.xml").write_text("\n".join(sm))
    (DIST / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {cfg['site_url']}/sitemap.xml\n")
    (DIST / "404.html").write_text(sub(HEAD.format(title="Pagina niet gevonden", description="", url="/404.html", lang="nl", nav=NAV["nl"],
                                                       extra_head='<meta name="robots" content="noindex">')
                                       + '<div class="wrap narrow"><h1>Pagina niet gevonden</h1><p><a href="/">Naar de homepage</a></p></div>'
                                       + FOOT.format(beacon="")))
    left = sorted({m for p in DIST.rglob("*.html") for m in re.findall(r"\{+[A-Z_]+\}+", p.read_text())})
    print(f"built {len(urls)} pages -> {DIST}" + (f"  (unresolved: {left})" if left else ""))


if __name__ == "__main__":
    main()
