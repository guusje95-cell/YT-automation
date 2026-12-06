/* Boekfris calculators. Mirrors product/tax_reference.py (tested against it in site/test_site.mjs).
   window.BF_PARAMS is injected by build.py from product/params.json. */
(function () {
  const P = window.BF_PARAMS;
  const eur = (v, d = 0) => "€ " + (Math.round(v * 10 ** d) / 10 ** d).toLocaleString("nl-NL", { minimumFractionDigits: d, maximumFractionDigits: d });
  const num = (id) => { const el = document.getElementById(id); if (!el) return 0; const v = parseFloat(String(el.value).replace(/\./g, "").replace(",", ".")); return isNaN(v) ? 0 : v; };
  const val = (id) => (document.getElementById(id) || {}).value;

  function box1(b, p) { b = Math.max(0, b); return Math.min(b, p.schijf1_grens) * p.schijf1_tarief + Math.max(0, Math.min(b, p.schijf2_grens) - p.schijf1_grens) * p.schijf2_tarief + Math.max(0, b - p.schijf2_grens) * p.schijf3_tarief; }
  function ahk(i, p) { return Math.max(0, p.ahk_max - Math.max(0, i - p.ahk_start) * p.ahk_pct); }
  function ak(a, p) {
    a = Math.max(0, a);
    if (a <= p.ak_b1) return a * p.ak_p1;
    if (a <= p.ak_b2) return p.ak_base2 + (a - p.ak_b1) * p.ak_p2;
    if (a <= p.ak_b3) return p.ak_base3 + (a - p.ak_b2) * p.ak_p3;
    return Math.max(0, p.ak_max - (a - p.ak_b3) * p.ak_p4);
  }
  function reserve(winst, year, uren, starter) {
    const p = P[String(year)];
    const za = uren ? p.zelfstandigenaftrek : 0, sa = uren && starter ? p.startersaftrek : 0;
    const na = Math.max(0, winst - za - sa), mkb = na * p.mkb_vrijstelling, bel = na - mkb;
    const ib = box1(bel, p), k1 = ahk(bel, p), k2 = ak(bel, p), ibn = Math.max(0, ib - k1 - k2);
    const zvw = Math.min(bel, p.zvw_max) * p.zvw_pct;
    return { ondernemersaftrek: za + sa, mkb, belastbaar: bel, ib_bruto: ib, ahk: k1, ak: k2, ib_netto: ibn, zvw, totaal: ibn + zvw };
  }
  function kia(i, year) {
    const p = P[String(year || 2027)];
    if (i < p.kia_min) return 0;
    if (i <= p.kia_b1) return i * p.kia_pct;
    if (i <= p.kia_b2) return p.kia_fixed;
    if (i <= p.kia_max) return Math.max(0, p.kia_fixed - (i - p.kia_b2) * p.kia_afbouw);
    return 0;
  }
  function incasso(h) {
    const k = 0.15 * Math.min(h, 2500) + 0.10 * Math.max(0, Math.min(h, 5000) - 2500) + 0.05 * Math.max(0, Math.min(h, 10000) - 5000)
      + 0.01 * Math.max(0, Math.min(h, 200000) - 10000) + 0.005 * Math.max(0, h - 200000);
    return Math.max(40, Math.min(6775, k));
  }
  window.BF = { reserve, box1, ahk, ak, kia, incasso };
  const EN = document.documentElement.lang === "en";
  const L = (nl, en) => (EN ? en : nl);

  function rows(list) { return '<table class="br">' + list.map(([a, b]) => `<tr><td>${a}</td><td>${b}</td></tr>`).join("") + "</table>"; }

  const calcs = {
    reserve() {
      const w = num("winst"), y = val("jaar"), u = val("uren") === "ja", s = val("starter") === "ja";
      const r = reserve(w, y, u, s);
      const pct = w > 0 ? r.totaal / w : 0;
      return `<div>${L("Zet ongeveer opzij voor", "Set aside roughly, for")} ${y}:</div><div class="big">${eur(r.totaal)}</div>
        <div>${(pct * 100).toFixed(1).replace(".", L(",", "."))}% ${L("van je winst", "of your profit")} · ${eur(r.totaal / 12)} ${L("per maand", "per month")}</div>` +
        rows([[L("Winst", "Profit"), eur(w)], [L("Zelfstandigen- + startersaftrek", "Self-employed + starter's deduction"), "− " + eur(r.ondernemersaftrek)], [L("MKB-winstvrijstelling (12,7%)", "SME profit exemption (12.7%)"), "− " + eur(r.mkb)],
          [L("Belastbare winst", "Taxable profit"), eur(r.belastbaar)], [L("Inkomstenbelasting (bruto)", "Income tax (gross)"), eur(r.ib_bruto)], [L("Algemene heffingskorting", "General tax credit"), "− " + eur(r.ahk)],
          [L("Arbeidskorting", "Labour tax credit"), "− " + eur(r.ak)], [L("Inkomstenbelasting", "Income tax"), eur(r.ib_netto)], [L("Bijdrage Zvw", "Zvw health contribution"), eur(r.zvw)]]);
    },
    uren() {
      const pw = num("pw"), wk = num("weken"), done = num("gedaan"), left = num("resterend");
      const target = P["2027"].urencriterium;
      const proj = done + pw * left;
      const need = left > 0 ? Math.max(0, (target - done) / left) : 0;
      const ok = proj >= target;
      const full = pw * wk;
      return `<div class="big">${ok ? "✓ Je haalt het" : "✗ Nog niet"}</div>
        <div>Verwacht dit jaar: <b>${Math.round(proj)} uur</b> van ${target}.</div>` +
        rows([["Nog nodig per week (resterende weken)", need.toFixed(1).replace(".", ",") + " uur"],
          ["Op jaarbasis bij dit tempo (" + wk + " werkweken)", Math.round(full) + " uur"],
          ["Gemiddeld nodig over 46 werkweken", (target / 46).toFixed(1).replace(".", ",") + " uur/week"]]);
    },
    tarief() {
      const netto = num("netto") * 12, uw = num("uurweek"), wk = num("werkweken"), kosten = num("kosten"),
        pens = num("pensioen") / 100, aov = num("aov") * 12, y = val("jaar");
      // binary search: winst such that winst - tax - pension - aov = netto
      let lo = 0, hi = 1e6;
      for (let i = 0; i < 80; i++) {
        const m = (lo + hi) / 2, r = reserve(m, y, true, false);
        const left = m - r.totaal - m * pens - aov;
        if (left < netto) lo = m; else hi = m;
      }
      const winst = hi, omzet = winst + kosten, uren = uw * wk;
      const r = reserve(winst, y, true, false);
      return `<div>Minimaal uurtarief (excl. btw):</div><div class="big">${uren > 0 ? eur(omzet / uren, 2) : "–"}</div>` +
        rows([["Benodigde omzet per jaar", eur(omzet)], ["Bedrijfskosten", eur(kosten)], ["Winst", eur(winst)],
          ["Inkomstenbelasting + Zvw", eur(r.totaal)], ["Pensioen (" + Math.round(pens * 100) + "% van winst)", eur(winst * pens)],
          ["AOV-premie", eur(aov)], ["Netto per maand", eur(netto / 12)], ["Declarabele uren per jaar", Math.round(uren)]]);
    },
    kia() {
      const i = num("investering"), y = val("jaar"), k = kia(i, y), p = P[String(y)];
      const benefit = k * 0.873 * 0.38;
      return `<div>${L("Je investeringsaftrek (KIA)", "Your investment deduction (KIA)")}:</div><div class="big">${eur(k)}</div>` +
        rows([[L("Totaal geïnvesteerd in bedrijfsmiddelen ≥ € 450", "Total invested in assets ≥ € 450"), eur(i)],
          [L("Drempel", "Threshold"), eur(p.kia_min)], [L("Indicatief belastingvoordeel (±38% na MKB-vrijstelling)", "Indicative tax saving (±38% after SME exemption)"), eur(benefit)]]) +
        (i > 0 && i < p.kia_min ? `<p>${L("Onder de drempel: geen KIA. Overweeg aankopen te bundelen in één jaar.", "Below the threshold: no KIA.")}</p>` : "");
    },
    incasso() {
      const h = num("hoofdsom"), dagen = num("dagen"), soort = val("klant");
      const rate = soort === "consument" ? P["2027"].rente_consument : P["2027"].rente_handel;
      const k = h > 0 ? incasso(h) : 0, rente = h * rate * dagen / 365;
      return `<div>${L("Incassokosten volgens de wettelijke staffel", "Statutory collection costs")}:</div><div class="big">${eur(k, 2)}</div>` +
        rows([[L("Openstaand bedrag", "Outstanding amount"), eur(h, 2)], [L("Wettelijke rente", "Statutory interest") + ` (${(rate * 100).toFixed(1).replace(".", ",")}%, ${dagen} ${L("dagen", "days")})`, eur(rente, 2)],
          [L("Totaal te vorderen", "Total claim"), eur(h + k + rente, 2)]]) +
        (soort === "consument" ? `<p>${L("Consument: je mag incassokosten pas rekenen na een correcte 14-dagenbrief.", "Consumer: only after a compliant 14-day letter.")}</p>` : "");
    },
    btw() {
      const b = num("bedrag"), t = parseFloat(val("tarief")), mode = val("richting");
      const excl = mode === "excl" ? b : b / (1 + t), btw = excl * t;
      return `<div class="big">${eur(excl + btw, 2)} incl.</div>` + rows([["Bedrag excl. btw", eur(excl, 2)], ["Btw " + Math.round(t * 100) + "%", eur(btw, 2)], ["Bedrag incl. btw", eur(excl + btw, 2)]]);
    },
  };

  document.querySelectorAll("form.calc").forEach((f) => {
    const run = () => { const out = f.querySelector(".out"); out.innerHTML = calcs[f.dataset.calc](); };
    f.addEventListener("input", run); f.addEventListener("submit", (e) => { e.preventDefault(); run(); }); run();
  });
})();
