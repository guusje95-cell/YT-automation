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
  window.BF = { reserve, box1, ahk, ak };

  function rows(list) { return '<table class="br">' + list.map(([a, b]) => `<tr><td>${a}</td><td>${b}</td></tr>`).join("") + "</table>"; }

  const calcs = {
    reserve() {
      const w = num("winst"), y = val("jaar"), u = val("uren") === "ja", s = val("starter") === "ja";
      const r = reserve(w, y, u, s);
      const pct = w > 0 ? r.totaal / w : 0;
      return `<div>Zet ongeveer opzij voor ${y}:</div><div class="big">${eur(r.totaal)}</div>
        <div>${(pct * 100).toFixed(1).replace(".", ",")}% van je winst · ${eur(r.totaal / 12)} per maand</div>` +
        rows([["Winst", eur(w)], ["Zelfstandigen- + startersaftrek", "− " + eur(r.ondernemersaftrek)], ["MKB-winstvrijstelling (12,7%)", "− " + eur(r.mkb)],
          ["Belastbare winst", eur(r.belastbaar)], ["Inkomstenbelasting (bruto)", eur(r.ib_bruto)], ["Algemene heffingskorting", "− " + eur(r.ahk)],
          ["Arbeidskorting", "− " + eur(r.ak)], ["Inkomstenbelasting", eur(r.ib_netto)], ["Bijdrage Zvw", eur(r.zvw)]]);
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
