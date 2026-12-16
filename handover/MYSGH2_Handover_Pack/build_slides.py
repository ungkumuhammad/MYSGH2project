"""MYSGH2 handover pack (Jun to Dec 2026): slide content as HTML (1920 x 1080), one S[n] per slide.
Run: python3 build_slides.py          -> html/        (tagged drafts, for PNG review)   then  node render_png.js  -> PNG/
     python3 build_slides.py --clean  -> html_clean/  + notes.json (clean deck for the PPTX; sources move to speaker notes)

Source tags written as [db] [web] [calc] [team] [ph] [gap] become chips on the drafts:
  DB   = our repositories (CLAUDE.md, memory.md, Licensor/, AWS/, tcoedatabase/ ...)   WEB = internet (give the URL in basis.md)
  CALC = our working (calc.py)   TEAM = team / user input   PH = placeholder / teaching example   GAP = not known yet
No-Fabrication Rule (CLAUDE.md section 7): every figure is DB, WEB, CALC (with working in calc.py) or a stated assumption; otherwise [gap].
Ported from the Taurus pipeline (taurusgentari repo, Terminal-Storage-Cracker-Briefing-Pack).
"""
import re, pathlib, sys, json
from icons import ico, badge, kpi, ihead, ico_at, icall

CLEAN = "--clean" in sys.argv
HERE = pathlib.Path(__file__).parent
OUT = HERE / ("html_clean" if CLEAN else "html")
OUT.mkdir(exist_ok=True)
for _f in OUT.glob("slide*.html"):
    _f.unlink()
LABEL = {"db": "DB", "web": "WEB", "calc": "CALC", "team": "TEAM", "ph": "PH", "gap": "GAP"}
FOOT = "MYSGH2 handover pack"          # footer on the tagged drafts only


def tags(s):
    return re.sub(r"\[(db|web|calc|team|ph|gap)\]", lambda m: f'<span class="t {m.group(1)}">{LABEL[m.group(1)]}</span>', s)


CLEAN_SUBS = []                       # (old, new) wording swaps for the clean deck, e.g. ("GAP: x", "to be confirmed")


def clean(h):
    """Clean-deck wording: gaps become plain language, tags and (DB)/(CALC) marks are removed."""
    for a, b in CLEAN_SUBS:
        h = h.replace(a, b)
    h = re.sub(r"<td>\s*\[gap\]\s*</td>", "<td>Not stated</td>", h)
    h = re.sub(r"\s*\[gap\]\s*</td>", " (TBC)</td>", h)
    h = re.sub(r"\s*\[ph\]", " (example)", h)
    h = re.sub(r"\s*\[(db|web|calc|team|gap)\]", "", h)
    h = re.sub(r"\s*\((DB|CALC|GAP|TEAM|WEB)\)", "", h)
    return h


NOTES = {}


def page(n, title, body, src, extra_css=""):
    if CLEAN:
        if n == 1:
            src = ("Speaker notes on each slide list the sources: our data (repo files), internet sources, and our own calculations. "
                   "Full citations are in basis.md and every calculation is in calc.py. ") + src
        src = re.sub(r"\s*<b>Tags on every slide:</b>.*$", "", src, flags=re.S)
        lab = {"db": "our data", "web": "internet", "calc": "calculated", "team": "team input", "ph": "example values", "gap": "open"}
        src = src.replace("[calc] (calc.py)", "(calculated, calc.py)").replace("[gap] cells:", "Cells marked Not stated or TBC:")
        src = src.replace("<b>Basis</b> ", "Basis. ").replace("&gt;", ">").replace("&lt;", "<")
        src = re.sub(r"\s*\[(db|web|calc|team|ph|gap)\](?=\s*(?:[.;,)]|$))", lambda m: f" ({lab[m.group(1)]})", src)
        NOTES[n] = (re.sub(r"<[^>]+>", "", src).replace("&amp;", "&").replace("[db]", "Our data:").replace("[web]", "Internet:")
                    .replace("[calc]", "Calculated:").replace("[team]", "Team input:").replace("[ph]", "Example values:")
                    .replace("[gap]", "(open)").replace("Sources Our data:", "Sources. Our data:"))
        return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><link rel="stylesheet" href="../slides.css">
<style>{extra_css}</style></head><body><div class="slide">
<div class="title">{clean(title)}</div>
<div class="content" style="bottom:60px">{clean(body)}</div>
</div></body></html>"""
    return tags(f"""<!DOCTYPE html><html><head><meta charset="utf-8"><link rel="stylesheet" href="../slides.css">
<style>{extra_css}</style></head><body><div class="slide">
<div class="title">{title}</div>
<div class="content">{body}</div>
<div class="src">{src}</div>
<div class="pg">{FOOT} · {n}</div>
</div></body></html>""")


# ---------------------------------------------------------------- building blocks
def H(num, icon, text, extra=""):
    """Section heading: cyan numbered circle + icon + text."""
    return f'<div class="h"{extra}><span class="num">{num}</span>{ico(icon, 34)}{text}</div>'


def card(icon, name, text, style=""):
    return (f'<div class="card" style="display:flex;gap:14px;align-items:flex-start;padding:13px 16px;{style}">{badge(icon, 50)}'
            f'<div><div style="font-size:20px;font-weight:700;margin-bottom:3px">{name}</div><div style="font-size:17.5px;line-height:1.28">{text}</div></div></div>')


ARROW = '<defs><marker id="a" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#65758B"/></marker></defs>'


def box(x, y, w, h, t1, t2="", fill="#FFFFFF", stroke="#E1E7EF", tc="#0F1729", fs=19, sw=1.5):
    """Diagram box inside an <svg data-native="1">: becomes native PowerPoint shapes."""
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
    cy = y + h / 2 + (0 if t2 else 7)
    s += f'<text x="{x+w/2}" y="{cy - (4 if t2 else 0)}" text-anchor="middle" font-weight="700" font-size="{fs}" fill="{tc}">{t1}</text>'
    if t2:
        s += f'<text x="{x+w/2}" y="{cy+20}" text-anchor="middle" font-size="{fs-3}" fill="{tc}">{t2}</text>'
    return s


def arrow(x1, y1, x2, y2, col="#65758B", w=2.5, dash=False):
    d = ' stroke-dasharray="7 5"' if dash else ''
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}"{d} marker-end="url(#a)"/>'


CFG = json.loads((HERE / "deck.config.json").read_text(encoding="utf-8"))


def chart_svg(name, w, h):
    """Bar chart for PNG drafts, drawn from deck.config.json['charts'][name] (single series, column bars).
    The <svg data-chart=NAME> wrapper is swapped for a native PowerPoint chart by build_pptx.js, from the same data."""
    c = CFG["charts"][name]
    vals, labs, cols = c["series"][0]["values"], c["labels"], c["colors"]
    top, bot, n = 34, 60, len(vals)
    ymax = c.get("max") or max(vals) * 1.15
    slot = (w - 40) / n
    bw = slot * 0.55
    fmt = c.get("format", "0.##")
    dec = len(fmt.split(".")[1]) if "." in fmt else 0
    s = f'<line x1="20" y1="{h-bot}" x2="{w-20}" y2="{h-bot}" stroke="#E1E7EF" stroke-width="2"/>'
    for i, (v, lab) in enumerate(zip(vals, labs)):
        bh = (h - top - bot) * v / ymax
        x = 20 + slot * i + (slot - bw) / 2
        s += f'<rect x="{x:.0f}" y="{h-bot-bh:.0f}" width="{bw:.0f}" height="{bh:.0f}" fill="#{cols[i % len(cols)]}"/>'
        s += f'<text x="{x+bw/2:.0f}" y="{h-bot-bh-8:.0f}" text-anchor="middle" font-size="22" font-weight="700" fill="#0F1729">{v:.{dec}f}</text>'
        s += f'<text x="{x+bw/2:.0f}" y="{h-bot+28}" text-anchor="middle" font-size="19" fill="#0F1729">{lab}</text>'
    return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" data-chart="{name}" font-family="Carlito,Calibri">{s}</svg>'


S = {}
P_, C_, M_, F_, B_ = "#60269E", "#00C8E8", "#65758B", "#0F1729", "#E1E7EF"


def t(x, y, s, fs=18, fw="400", col=F_, anc="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{anc}" font-size="{fs}" font-weight="{fw}" fill="{col}">{s}</text>'


def svg(w, h, inner, native=True):
    n = ' data-native="1"' if native else ''
    return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}"{n} font-family="Carlito,Calibri">{inner}</svg>'


def card(icon, name, text, style=""):
    """Handover-pack card: larger type than the pipeline default."""
    return (f'<div class="card" style="display:flex;gap:16px;align-items:center;padding:16px 20px;{style}">{badge(icon, 60)}'
            f'<div><div style="font-size:23px;font-weight:700;margin-bottom:4px">{name}</div><div style="font-size:20.5px;line-height:1.3">{text}</div></div></div>')


def acard(num, icon, name, text):
    """Numbered action / finding card."""
    return (f'<div class="card" style="display:flex;gap:18px;align-items:center;padding:18px 24px;flex:1">'
            f'<span class="num" style="width:48px;height:48px;font-size:26px">{num}</span>{badge(icon, 66)}'
            f'<div><div style="font-size:27px;font-weight:700;margin-bottom:6px">{name}</div>'
            f'<div style="font-size:23px;line-height:1.32">{text}</div></div></div>')


# ================================================================ 1 Agenda: chain + timeline + contents
chain = ARROW
chain += box(0, 48, 170, 110, "Green NH₃", "imported by sea", fs=21)
chain += arrow(172, 103, 200, 103)
chain += f'<rect x="206" y="4" width="672" height="190" rx="12" fill="#F8F4FC" stroke="{P_}" stroke-width="1.5" stroke-dasharray="6 5"/>'
chain += t(542, 28, "MMHE SITE, PASIR GUDANG, JOHOR", 17, "700", P_)
chain += box(220, 48, 200, 120, "Ammonia jetty", "unloading", "#FFFFFF", P_, fs=21)
chain += arrow(422, 108, 440, 108)
chain += box(444, 48, 200, 120, "NH₃ storage", "refrigerated", "#FFFFFF", P_, fs=21)
chain += arrow(646, 108, 664, 108)
chain += box(668, 48, 196, 120, "Cracker", "NH₃ → H₂ + N₂", P_, P_, "#FFFFFF", 21)
chain += arrow(880, 103, 896, 103)
chain += box(900, 48, 200, 110, "H₂ pipeline", "to Singapore", C_, C_, F_, 21)

ms = [("30 Jun", "Baseline, cracker", "data, P1 vs P2"), ("1–2 Jul", "Deck style,", "H₂ CCGT cost"),
      ("15–16 Jul", "Power-gen agent,", "50 MW matrix"), ("28 Jul", "Turbine vs engine,", "tools"),
      ("10 Sep", "OEM surveys", ""), ("17–19 Sep", "OEM readiness,", "OEM decks"),
      ("9 Oct", "Gentari brand", ""), ("16 Dec", "Taurus deck", "pipeline")]
tl = f'<line x1="20" y1="170" x2="1080" y2="170" stroke="{P_}" stroke-width="6"/>'
for i, (d, a, b) in enumerate(ms):
    x = 70 + i * 137
    up = i % 2 == 0
    tl += f'<line x1="{x}" y1="{136 if up else 170}" x2="{x}" y2="{170 if up else 204}" stroke="#C9B3E2" stroke-width="2"/>'
    tl += f'<circle cx="{x}" cy="170" r="13" fill="#FFFFFF" stroke="{P_}" stroke-width="6"/>'
    y0 = 46 if up else 236
    tl += t(x, y0, d, 25, "700", P_) + t(x, y0 + 30, a, 20) + (t(x, y0 + 55, b, 20) if b else "")
S[1] = ("Agenda", "The work moved from the hydrogen supply chain to the Singapore power block, then to OEM readiness, between 30 Jun and 16 Dec 2026", f"""
<div class="flex" style="height:100%">
 <div class="col" style="width:1100px;gap:14px">
  {H(1, "route", "The MYSGH2 value chain")}
  {svg(1100, 200, chain)}
  {H(2, "calendar", "What we did, by date [db]")}
  {svg(1100, 330, tl)}
 </div>
 <div class="col" style="flex:1">
  <div class="card" style="padding:22px 24px">
   <div class="h"><span class="num">3</span>Contents</div>
   <table class="lg" style="font-size:22px">
    <tr><th style="width:60px">Part</th><th>Topic</th><th style="width:90px">Slides</th></tr>
    <tr><td class="b">A</td><td><b>Hydrogen supply chain</b><br><span class="muted">Cracker data room, P1 vs P2, H₂ CCGT cost</span></td><td>2–4</td></tr>
    <tr><td class="b">B</td><td><b>Singapore power block</b><br><span class="muted">Ammonia engine vs gas turbine</span></td><td>5–7</td></tr>
    <tr><td class="b">C</td><td><b>OEM readiness</b><br><span class="muted">Surveys, OEM commercial decks</span></td><td>8–9</td></tr>
    <tr><td class="b">D</td><td><b>Status and next steps</b><br><span class="muted">Brand, permutations, open items, actions</span></td><td>10–13</td></tr>
   </table>
  </div>
  {icall("book", "<b>Read <span style='font-family:monospace'>memory.md</span> first.</b> It holds every decision, assumption and source behind these slides.")}
 </div>
</div>""", """<b>Sources</b> [db] CLAUDE.md sections 1–2 (value chain, site); git history of main and memory.md section 8 changelog (dates). <b>Tags on every slide:</b> [db] our data · [web] internet · [calc] our calculation · [team] team input · [ph] placeholder · [gap] not known yet.""")

# ================================================================ 2 Phase 1: data room
lic = [("KBR", "H2ACT® · TIP Rev 0, 23 Dec 2025", "Hanwha 219 and 173 MTPD, ISU 10 MTPD references; TRL 9 by 2028"),
       ("Casale", "MACH™ · A23070S, 5 Dec 2025", "Scale 1,300+ MTPD; TRL 7–8; H₂-rich burner since 2019"),
       ("Duiker", "AHC · proposal 122380, 5 Dec 2025", "SCO + reactor + PSA at 50 barg; tube life 200,000 h; TRL 8; Ammonex pilot")]
lic_rows = "".join(f"<tr><td class='b'>{a}</td><td>{b}</td><td>{c} [db]</td></tr>" for a, b, c in lic)
S[2] = ("Data_room", "On 30 Jun we set up the repo baseline and a cracker data room with three licensor packages and two tolling benchmarks", f"""
<div class="flex" style="height:100%">
 <div class="col" style="flex:1.3">
  {H(1, "doc", "Cracker licensor packages, Dec 2025")}
  <table class="lg" style="font-size:22px">
   <tr><th style="width:120px">Licensor</th><th style="width:330px">Technology and document</th><th>References and maturity</th></tr>
   {lic_rows}
  </table>
  {H(2, "book", "Also added on 30 Jun")}
  <div class="col" style="gap:14px">
   {card("shield", "Project rules", "CLAUDE.md and memory.md: scope, cited baseline, no-fabrication rule")}
   {card("link", "Tolling benchmarks", "VTTI (Project Amplifhy) and Linde–Vopak–Gentari LOI, Antwerp, 20 Aug 2025 [db]")}
   {card("gear", "Cracker database", "Refreshed with the Dec 2025 packages; e.g. Casale carbon intensity 0.136 → 0 [db]")}
  </div>
 </div>
 <div class="col" style="flex:0.8">
  {H(3, "dollar", "Indicative terms, Nippon Sanso / LBC (NL)")}
  {kpi("tank", "40 €/t", "NH₃ terminal throughput fee (±40 %), 100 % take-or-pay, 15 years [db]")}
  {kpi("flame", "€50 M/yr", "cracking fee for a 100 ktpa full capacity reservation, ≈ €4.17 M a month [calc]")}
  {icall("warn", "<b>Check before use.</b> The files are machine-converted from PDF. Open gaps are marked in red in the database, e.g. Duiker 50 vs 20 barg [gap]")}
 </div>
</div>""", """<b>Sources</b> [db] Licensor/kbr/kbr-johor-hub.md; Licensor/Casale/*.md; Licensor/duiker/duiker-johor-hub.md; Licensor/technip-offer-lbc-tolling.md (Nippon Sanso / LBC indicative offer, not binding); tolling/vtti, tolling/vopak; tcoedatabase/WIP_Ammonia_Cracker_Database.md; memory.md section 8 (30 Jun 2026). €50 M / 12 = €4.17 M per month [calc] (calc.py).""")

# ================================================================ 3 P1 vs P2
pp = ARROW
pp += t(0, 22, "P1", 22, "700", P_, "start")
pp += box(40, 0, 150, 64, "NH₃, India", "", "#FFFFFF", B_, F_, 17) + arrow(192, 32, 214, 32)
pp += box(218, 0, 170, 64, "Ship to MMHE", "", "#FFFFFF", B_, F_, 17) + arrow(390, 32, 412, 32)
pp += box(416, 0, 150, 64, "Crack", "89–91 %", P_, P_, "#FFFFFF", 17) + arrow(568, 32, 590, 32)
pp += box(594, 0, 190, 64, "16″ H₂ pipe", "15–20 barg", "#FFFFFF", P_, F_, 17) + arrow(786, 32, 808, 32)
pp += box(812, 0, 148, 64, "H₂ CCGT", "Singapore", C_, C_, F_, 17)
pp += t(0, 120, "P2", 22, "700", "#0093AD", "start")
pp += box(40, 98, 150, 64, "NH₃, India", "", "#FFFFFF", B_, F_, 17) + arrow(192, 130, 214, 130)
pp += box(218, 98, 368, 64, "Ship straight to Singapore", "", "#FFFFFF", B_, F_, 17) + arrow(588, 130, 808, 130, dash=True)
pp += t(698, 120, "no cracking", 16, "400", M_)
pp += box(812, 98, 148, 64, "NH₃ CCGT", "Singapore", C_, C_, F_, 17)
S[3] = ("P1_vs_P2", "Cracking at MMHE and piping H₂ (P1) keeps 54.4 % of the energy vs 50.7 % for shipping NH₃ (P2), pending an MHI check", f"""
<div class="flex" style="height:100%">
 <div class="col" style="width:990px;gap:14px">
  {H(1, "route", "Two permutations, same 650 ktpa NH₃ from India [db]")}
  {svg(960, 164, pp)}
  {H(2, "chart", "Well-to-wire energy retained, % LHV (Rev 1)")}
  <div class="card" style="padding:10px 14px">{chart_svg("p1p2", 940, 330)}</div>
  <div class="muted small">Base = sourced turbines. Parity = a hypothetical large 100 % NH₃ turbine at ~55 %+ [db]</div>
 </div>
 <div class="col" style="flex:1">
  {H(3, "bulb", "Why P1 wins")}
  <div class="card"><ul>
   <li>H₂ can run in a ~64 % H-class machine (GE 9HA.02) [db]</li>
   <li>100 % NH₃ only in a ~51 % 40 MW-class machine (MHI H-25) [db]</li>
   <li>That ~13-point gap [calc] outweighs the ~11 % cracking loss [db]</li>
   <li style="margin-bottom:0">P2 wins only if a large ~55 %+ NH₃ turbine exists [db]</li>
  </ul></div>
  <div class="flex" style="gap:16px">
   {kpi("flame", "~13 pts", "turbine gap, H₂ vs NH₃ [calc]", 40)}
   {kpi("gear", "~11 %", "cracking loss [db]", 40)}
  </div>
  {icall("warn", "<b>Re-check before relying on this.</b> The H-25 34.8 % simple-cycle figure behind P2 may be the natural-gas spec, not ammonia (flagged 28 Jul). Needs an MHI query [gap]")}
 </div>
</div>""", """<b>Sources</b> [db] permutations/P1_vs_P2_well-to-wire_energy.md (Rev 1) and P1_vs_P2_comparison_deck.pptx; memory.md sections 3–4 (GE 9HA.02 64 % NG CC; MHI H-25 34.8 % SC → ~51 % CC; cracking 89–91 % from Casale / Duiker documents; 16″, 15–20 barg). 64 − 51 = 13 points [calc]. H-25 ammonia-specific efficiency not confirmed [gap].""")

# ================================================================ 4 H2 CCGT capex
rows = [("NG H-class CCGT, engineering basis (2023$)", "EIA / Sargent & Lundy", 900, 1100, "#94A3B8", "$900–1,100"),
        ("NG CCGT, 2025 market", "Wood Mackenzie supply crunch", 2200, 2800, "#94A3B8", "$2,200–2,800"),
        ("IPP Renewed, MHI M501JAC, 840 MW", "H₂-blend ready", 1030, 1030, M_, "≈ $1,030"),
        ("Long Ridge, GE 7HA.02, 485 MW", "H₂-blend ready", 1235, 1235, M_, "≈ $1,235"),
        ("100 % H₂ CCGT, normal market", "Derived in this study", 1000, 1400, P_, "$1,000–1,400"),
        ("100 % H₂ CCGT, constrained market", "Derived in this study", 2400, 3200, P_, "$2,400–3,200")]
X0, PW, VMAX = 440, 560, 3500
sx = lambda v: X0 + v / VMAX * PW
rg = ""
for v in (0, 1000, 2000, 3000):
    rg += f'<line x1="{sx(v):.0f}" y1="10" x2="{sx(v):.0f}" y2="512" stroke="{B_}" stroke-width="1.5"/>' + t(f"{sx(v):.0f}", 538, f"{v:,}", 17, "400", M_)
for i, (lab, sub, a, b, col, vt) in enumerate(rows):
    y = 30 + i * 82
    bold = "700" if col == P_ else "400"
    rg += t(0, y + 14, lab, 20, bold, F_, "start") + t(0, y + 38, sub, 16, "400", M_, "start")
    if a == b:
        rg += f'<circle cx="{sx(a):.0f}" cy="{y+20}" r="11" fill="{col}"/>'
    else:
        rg += f'<rect x="{sx(a):.0f}" y="{y+8}" width="{sx(b)-sx(a):.0f}" height="26" rx="13" fill="{col}"/>'
    rg += t(1020, y + 28, vt, 21, "700", P_ if col == P_ else F_, "start")
S[4] = ("H2_CCGT_cost", "A 100 % H₂ CCGT is estimated at $1,000–1,400/kW in a normal market and $2,400–3,200/kW today, with no OEM quote behind it", f"""
<div class="flex" style="height:100%">
 <div class="col" style="width:1180px">
  {H(1, "chart", "Installed cost, USD per kW [db]")}
  <div class="card" style="padding:18px 22px">{svg(1150, 550, rg)}</div>
  {icall("pencil", "<b>Also on 1 Jul:</b> a style guide was extracted from the reference deck (title purple #7030A0, Verdana). The Gentari brand replaced it for new work on 9 Oct [db]")}
 </div>
 <div class="col" style="flex:1">
  {H(2, "warn", "Read with care")}
  {icall("question", "<b>No OEM quote exists.</b> No 100 % H₂ CCGT is operating yet, so the range is derived, not quoted [gap]")}
  {icall("globe", "<b>US data only.</b> No Singapore / ASEAN EPC benchmark was found [gap]")}
  {kpi("chart", "+195 %", "NG turbine price rise since ~2020, supply crunch (Wood Mackenzie) [db]", 40)}
  {kpi("flame", "~+8.5 %", "H₂-firing premium on the GT subsystem only (Chalmers 2022) [db]", 40)}
 </div>
</div>""", """<b>Sources</b> [db] market_research/H2_CCGT_capex_market_study.md: EIA AEO2025 / Sargent & Lundy; Wood Mackenzie; Mitsubishi Power (IPP Renewed, $865 M / 840 MW); GE Vernova (Long Ridge, ~$599 M / 485 MW); Chalmers 2022 (~+8.5 % H₂ premium on the GT subsystem). Derived range, not an OEM / EPC quote. presentationstyle/Design_Style_Guide.md.""")

# ================================================================ 5 50 MW data centre
cmp = [("gauge", "Part-load efficiency", "<b>&gt;46 %</b> (pulse)", "&lt;36 % (aeroderivative GT)"),
       ("flame", "Peak efficiency on NH₃", "~46–49 % simple cycle", "<b>~51 %</b> (H-25, 1×1 CC)"),
       ("drop", "Water", "<b>&lt;5 L/h</b>", "~780 L/MWh"),
       ("clock", "Start and modularity", "<b>~2 min, black start, N+1 units</b>", "Slower start, one coarse train"),
       ("pin", "Footprint", "Larger", "<b>Smaller per MW</b>"),
       ("check", "Buyable at 50 MW on 100 % NH₃", "No, pre-commercial", "No, pre-commercial")]
cmp_rows = "".join(f"<tr><td class='b'>{ihead(i, a, 30)}</td><td>{b} [db]</td><td>{c} [db]</td></tr>" for i, a, b, c in cmp)
S[5] = ("50MW_datacentre", "For a 50 MW data centre on 100 % NH₃, neither engine nor turbine can be bought today, and the engine suits a clean share that grows unit by unit", f"""
<div class="flex" style="height:100%">
 <div class="col" style="flex:1.45">
  {H(1, "chart", "50 MW data-centre matrix, 15–16 Jul (first pass)")}
  <table class="lg xl" style="font-size:23px">
   <tr><th style="width:400px">Criterion</th><th>Ammonia gas engine</th><th>Ammonia CCGT</th></tr>
   {cmp_rows}
  </table>
  {icall("question", "<b>To confirm:</b> total data-centre demand, target date for 100 % clean supply, and grid connection terms [gap]")}
 </div>
 <div class="col" style="flex:0.8">
  {H(2, "people", "Use case")}
  {kpi("gauge", "50 MW", "firm clean block on 100 % NH₃; the grid tops up until NH₃ is affordable [team]")}
  {H(3, "bulb", "Provisional read")}
  <div class="panel" style="font-size:22px;line-height:1.32">The <b>engine</b> fits a clean share that grows unit by unit. This still holds for load-following duty after the 28 Jul study [db]</div>
  {card("gear", "Tools built", "Power-generation expert agent; scoring weightage matrix template [db]")}
 </div>
</div>""", """<b>Sources</b> [db] AWS/research_OEM/50MW_datacenter_NH3_engine_vs_CCGT_matrix.md (Wärtsilä, Mitsubishi Power, MAN ES, EIA AEO2025, GridLab); .claude/agents/powergen-engine-vs-turbine.md; scoring_matrix/Scoring_Weightage_Matrix_Template.md. [team] Use case defined by the user (memory.md section 3, 16 Jul 2026).""")

# ================================================================ 6 Turbine flips
S[6] = ("Turbine_ahead", "Three 2026 developments moved the gas turbine ahead of the engine for stationary ammonia power in Singapore", f"""
<div class="flex" style="height:100%">
 <div class="col" style="flex:1.15">
  {H(1, "flag", "What changed (28 Jul master comparison, Rev 1)")}
  {acard(1, "flame", "IHI + GE Vernova, Mar 2026", "100 % NH₃ burned in full-scale F-class combustion hardware. Retrofit kit for 6F.03 / 7F / 9F targeted for <b>2030</b> [db]")}
  {acard(2, "clock", "IHI IM270, 2 MW: ~3,000 h on liquid NH₃", "Including load-rejection tests. NOx <b>&lt;7 ppm</b> after DeNOx; <b>&gt;99 %</b> GHG cut including N₂O [db]")}
  {acard(3, "pin", "Singapore's own NH₃ power project is a turbine", "EMA / MPA, Keppel-led, Jurong Island: <b>55–65 MWe</b> by direct NH₃ combustion in a gas turbine plant, in FEED [db]")}
 </div>
 <div class="col" style="flex:0.85">
  {H(2, "chart", "Other points that matter")}
  {kpi("warn", "273×", "warming effect of N₂O vs CO₂ (100-yr). The turbine destroys it in the combustor; the engine needs three catalyst beds [db]", 42)}
  {kpi("weight", "150–153 vs 156–166", "ktpa NH₃ at 50 MWe, 90 % CF: CCGT vs engine [calc]", 38)}
  {kpi("gear", "54 % vs 47.7 %", "cracked-NH₃ vs liquid-NH₃ combined cycle, only with GT heat integration [db]", 38)}
  {icall("bulb", "The 15–16 Jul engine read still stands for load-following duty. The two conclusions depend on duty [db]")}
 </div>
</div>""", """<b>Sources</b> [db] AWS/research_OEM/NH3_gas_turbine_vs_gas_engine_comprehensive_comparison.md (Rev 1; IHI, GE Vernova, EMA / MPA, Keppel, IPCC AR6 for N₂O); memory.md sections 2 and 6. [calc] Fuel = 50 MW × 7,884 h × 3.6 GJ/MWh ÷ 18.6 MJ/kg ÷ efficiency (46–49 % engine, 50–51 % CCGT), calc.py. NH₃ CAPEX premium unpublished for both technologies [gap].""")

# ================================================================ 7 Cycle + tools
S[7] = ("Cycle_and_tools", "Combined cycle adds about 20 points to a turbine but only 5 to an engine, and a 100 MW block would burn 43–51 % of the 650 ktpa stream", f"""
<div class="flex" style="height:100%">
 <div class="col" style="width:980px;gap:14px">
  {H(1, "chart", "Net efficiency, % LHV, natural gas reference machines")}
  <div class="card" style="padding:10px 14px">{chart_svg("cycle", 940, 360)}</div>
  <div class="muted small">Turbine = GE 6F.03 (simple cycle implied from 88 / 135 MW [calc]); engine = Wärtsilä 34SG → Flexicycle. Combined-cycle values are lower bounds (&gt;57 %, &gt;54 %) [db]</div>
  <div class="flex" style="gap:16px">
   {kpi("flame", "+19.8 pts", "turbine, simple → combined [calc]", 40)}
   {kpi("gear", "+5.1 pts", "engine, simple → combined [calc]", 40)}
  </div>
 </div>
 <div class="col" style="flex:1">
  {H(2, "weight", "Fuel and land, 28 Jul")}
  {kpi("tank", "282–332 ktpa", "NH₃ for a 100 MW block, 43–51 % of the 650 ktpa stream. Fuel supply may bind first [calc]", 40)}
  {kpi("pin", "0.11–0.14 vs 0.33–0.56", "acres/MW, turbine vs engine plant. NG basis: a floor, excluding NH₃ safety zones [db]", 36)}
  {card("bulb", "Well to Wake infographic", "Interactive calculator: 1 kg NH₃ to the wire for each pathway; every default tagged sourced / assumption / derived / not published [db]")}
 </div>
</div>""", """<b>Sources</b> [db] AWS/research_OEM/DECK_combined_cycle_GT_vs_GE_100MW_datacenter.md (GE 6F.03 88 MW SC / 135 MW CC / &gt;57 %; Wärtsilä 34SG 48.9 %, Flexicycle &gt;54 %; 282–332 ktpa); NH3_powerplant_land_footprint_study.md (UAMPS filing; Power Engineering 3–4× ratio); NH3_ammonia_energy_pathway_infographic.html. [calc] 57 × 88/135 = 37.2 %; 57 − 37.2 = 19.8; 54 − 48.9 = 5.1; 282/650 = 43 %, 332/650 = 51 % (calc.py).""")

# ================================================================ 8 OEM surveys
S[8] = ("OEM_surveys", "The OEM surveys put Malaysia on the ammonia-turbine map through the IHI–PETRONAS–Gentari demo at Kertih", f"""
<div class="flex" style="height:100%">
 <div class="col" style="flex:1">
  {H(1, "pin", "Malaysian precedent")}
  <div class="panel" style="padding:28px 30px;font-size:26px">
   <div style="display:flex;gap:18px;align-items:center;margin-bottom:14px">{badge("pin", 72)}
    <div style="font-size:28px;font-weight:700;line-height:1.2;color:#60269E">2 MW IHI IM270 gas turbine on 100 % NH₃</div></div>
   <ul class="big">
    <li style="font-size:25px;margin-bottom:14px">Partners: IHI, PETRONAS, Gentari [db]</li>
    <li style="font-size:25px;margin-bottom:14px">JCDA signed 10 Apr 2026 [db]</li>
    <li style="font-size:25px;margin-bottom:14px">Site: PCG ammonia plant, Kertih Integrated Petrochemical Complex, Terengganu [db]</li>
    <li style="font-size:25px;margin-bottom:0">Demonstration start FY2027 [db]</li>
   </ul>
  </div>
  {icall("question", "<b>Open question:</b> is this a usable permitting and technical precedent for MYSGH2? [gap]")}
 </div>
 <div class="col" style="flex:1">
  {H(2, "globe", "OEM surveys, 10 Sep")}
  {card("gear", "IHI 18V28ADF: first stationary NH₃ genset with a sales date", "6,000 kW class, land-based. Demo done JFY2026, commercial sales from <b>JFY2027</b>. Aimed at data centres and industrial parks [db]")}
  {card("flame", "Wärtsilä 31H2 on 100 % H₂, Spanish grid, Jun 2026", "4.6–10.4 MW per unit. Most advanced utility-scale 100 % H₂ engine found; no ammonia engine at that scale [db]")}
  {kpi("globe", "2 × 22", "OEM rows surveyed: ammonia-fired and hydrogen-fired, turbines and 2- and 4-stroke engines [db]", 40)}
  {icall("warn", "Several OEM sites were blocked by the session proxy; figures come from search extracts. Re-open at source before investment-grade use [gap]")}
 </div>
</div>""", """<b>Sources</b> [db] AWS/power_generation/oem_surveys/Ammonia-Fired_PowerGen_OEM_Survey.md and Hydrogen-Fired_PowerGen_OEM_Survey.md (each claim linked to a news item; e.g. ammoniaenergy.org on IHI–PETRONAS); AWS/comm_OEM/20260827_For_Gentari_IHI_AVC_Business_Ammonia_Engine_Presentation.md (JCDA date, Kertih site); memory.md sections 5–6.""")

# ================================================================ 9 OEM readiness
S[9] = ("OEM_readiness", "The OEMs' own decks confirmed IHI's 28AGS-AM, moved Wärtsilä 25 Ammonia deliveries to 2026, and showed HiMSEN is marine-only", f"""
<div class="flex" style="height:100%">
 <div class="col" style="width:960px;gap:10px">
  <div class="card" style="padding:8px"><img src="../img_src/ammonia_gas_engine_readiness_timeline_merged.png" alt="Ammonia gas engine readiness timeline" style="width:940px;height:726px;display:block"></div>
 </div>
 <div class="col" style="flex:1">
  {H(1, "check", "Resolved with OEM commercial decks, 19 Sep")}
  {acard(1, "gear", "IHI 28AGS-AM is real", "100 % NH₃ land engine, commercial from 2028 [db]. The earlier “not a product” finding is retracted")}
  {acard(2, "ship", "Wärtsilä 25 Ammonia from 2026", "Eidesvik end 2026; Skarv genset Q4 2026; Navigator Amon 2027 [db]")}
  {acard(3, "anchor", "HiMSEN is marine-only", "Type tests: H22CDF-LA Oct 2024, H32CDF-LA Oct 2025. No stationary genset shown [db]")}
  {icall("calendar", "<b>Gentari pathway to ~2032 is illustrative.</b> RFP to pre-FEED are your inputs [team]; FEED, FID, EPC and commissioning durations are assumed [ph]")}
 </div>
</div>""", """<b>Sources</b> [db] AWS/comm_OEM/*.md (IHI → Gentari deck 27 Aug 2026; Wärtsilä → MISC deck 1 Sep 2026; HiMSEN ammonia engine deck); chart AWS/research_OEM/ammonia_gas_engine_readiness_timeline_merged.png (+ editable .pptx); memory.md sections 3, 5, 6. IHI also names this engine "AGX", 2028–2029, in the same deck [gap].""")

# ================================================================ 10 Brand, pipeline, repo
steps = ARROW
labels = [("Plan", "slide by slide"), ("PNG drafts", "tagged DB…GAP"), ("Review", "with the user"), ("Clean PPTX", "notes hold sources")]
for i, (a, b) in enumerate(labels):
    x = i * 182
    fill, tc = (P_, "#FFFFFF") if i == 3 else ("#FFFFFF", F_)
    steps += box(x, 6, 160, 110, a, b, fill, P_, tc, 21)
    if i < 3:
        steps += arrow(x + 162, 61, x + 180, 61)
repo = [("CLAUDE.md · memory.md", "Rules and project memory"), ("Licensor/ · tolling/", "Cracker packages, tolling benchmarks"),
        ("tcoedatabase/", "Cracker technology database"), ("permutations/", "P1 vs P2 study and deck"),
        ("market_research/", "H₂ CCGT capex study"), ("AWS/research_OEM/", "Engine vs turbine studies, timelines"),
        ("AWS/power_generation/ · comm_OEM/", "OEM surveys; OEM decks (confidential)"),
        ("presentationstyle/", "Brand, style guide, deck pipeline"), ("handover/", "This handover pack")]
repo_rows = "".join(f"<tr><td class='b' style='font-family:monospace;font-size:19px'>{a}</td><td>{b}</td></tr>" for a, b in repo)
S[10] = ("Brand_and_repo", "Gentari is now the registered brand, decks follow the Taurus pipeline, and every deliverable sits in a known folder", f"""
<div class="flex" style="height:100%">
 <div class="col" style="width:760px">
  {H(1, "pencil", "Gentari brand, 9 Oct")}
  <div class="flex" style="gap:16px">
   <div style="flex:1;background:#60269E;color:#fff;border-radius:12px;padding:26px 24px;font-size:26px"><b>Purple</b><br>#60269E</div>
   <div style="flex:1;background:#00C8E8;color:#0F1729;border-radius:12px;padding:26px 24px;font-size:26px"><b>Cyan</b><br>#00C8E8</div>
  </div>
  <div class="muted small">Source is a working draft, not an official guideline. Still needed: official typeface, logo files, PowerPoint master [gap]</div>
  {H(2, "gear", "Deck pipeline from Taurus, 16 Dec")}
  {svg(720, 124, steps)}
  {icall("check", "This pack is the first MYSGH2 deck built with it [db]")}
  {card("doc", "Audit trail per deck", "basis.md lists every source and gap; calc.py holds every calculation with its working [db]")}
 </div>
 <div class="col" style="flex:1">
  {H(3, "book", "Where things live")}
  <table class="lg xl" style="font-size:21.5px">
   <tr><th style="width:420px">Folder</th><th>Contents</th></tr>
   {repo_rows}
  </table>
 </div>
</div>""", """<b>Sources</b> [db] presentationstyle/Brand.md and brand/Gentari_brand_reference.png; presentationstyle/ppt-pipeline/README.md; repository tree on main. Font is still open: Calibri (pipeline) vs Inter (Brand.md) vs Verdana (legacy deck theme) [gap].""")

# ================================================================ 11 Permutation status
S[11] = ("Permutations", "Two permutations are compared on energy, but route, crossing, material and cost are still blank", f"""
{H(1, "route", "Permutation matrix (memory.md section 4)")}
<table class="lg xl" style="font-size:23px">
 <tr><th style="width:70px">ID</th><th>Route / landfall</th><th style="width:110px">Medium</th><th style="width:120px">Diameter</th><th style="width:150px">Pressure</th><th style="width:200px">Material</th><th style="width:250px">Throughput</th><th style="width:230px">Result so far</th></tr>
 <tr><td class="b">P0</td><td>Template [gap]</td><td>H₂</td><td>[gap]</td><td>[gap]</td><td>[gap]</td><td>[gap]</td><td>Template</td></tr>
 <tr><td class="b" style="color:#60269E">P1</td><td>MMHE (Johor) → Singapore, pipeline; landfall [gap]</td><td><b>H₂</b></td><td>16″ [db]</td><td>15–20 barg [db]</td><td>ASME B31.12; grade [gap]</td><td>650 ktpa NH₃ → ~89–100 ktpa H₂ [db]</td><td><b>54.4 %</b> well-to-wire, preferred [db]</td></tr>
 <tr><td class="b" style="color:#0093AD">P2</td><td>India → Singapore, no Johor</td><td><b>NH₃</b></td><td>n/a</td><td>n/a</td><td>n/a</td><td>650 ktpa NH₃ → NH₃ CCGT [db]</td><td>50.7 % well-to-wire [db]</td></tr>
</table>
<div class="flex" style="margin-top:26px;gap:24px">
 <div class="col" style="flex:1">
  {H(2, "question", "Not yet in the matrix")}
  {card("route", "Route and crossing", "Singapore landfall; subsea vs causeway-adjacent crossing [gap]")}
  {card("dollar", "Cost and risk columns", "CAPEX, OPEX, LCOH contribution, risk; phasing and parallel lines [gap]")}
 </div>
 <div class="col" style="flex:1">
  {H(3, "bulb", "Variants worth adding")}
  {card("ship", "Crack nearer demand", "Ship NH₃ further and crack in Singapore (CLAUDE.md section 4)")}
  {card("gear", "Cracked-NH₃ combined cycle", "54 % with GT heat integration (28 Jul study) [db]")}
 </div>
</div>""", """<b>Sources</b> [db] memory.md section 4 (P0–P2; P1 H₂ output ~100 ktpa with an NG-fired cracker, ~89 ktpa with clean firing); CLAUDE.md section 4 (permutation variables). [gap] cells: inputs not fixed yet; nothing is estimated.""")

# ================================================================ 12 Open items
qs = ["Singapore landfall / offtake point and H₂ purity spec", "NH₃ throughput target, Phase 1 and ultimate",
      "Ammonia carrier size and unloading rate at the MMHE jetty", "Storage autonomy (days) between ship calls",
      "Cracker vendor and heat source, and its carbon intensity", "Subsea vs land crossing of the Johor Strait: permits, right-of-way",
      "Which permutations are in scope for the first study round", "Is the Kertih IM270 demo a usable precedent?"]
cv = [("MHI H-25 34.8 %", "May not be ammonia-specific, yet it drives P1 vs P2"),
      ("NH₃ CAPEX premium", "Unpublished for engines and turbines; not estimated"),
      ("Converted documents", "Licensor and OEM Markdown is machine-converted"),
      ("Web sources", "Often proxy-blocked; taken from search extracts"),
      ("IHI naming", "28AGS-AM \"from 2028\" vs AGX \"2028–2029\" in one deck"),
      ("Singapore MoUs", "2022 MHI-linked MoUs vs 2025 Keppel FEED: link unconfirmed"),
      ("Gentari schedule", "Beyond pre-FEED is assumed, not a project plan")]
CLEAN_SUBS += [(f"{q} [gap]", q) for q in qs] + [("Template [gap]", "Template")]
q_rows = "".join(f"<tr><td class='b' style='width:46px'>{i+1}</td><td>{q} [gap]</td></tr>" for i, q in enumerate(qs))
c_rows = "".join(f"<tr><td class='b' style='width:250px'>{a}</td><td>{b}</td></tr>" for a, b in cv)
S[12] = ("Open_items", "Eight project-definition questions and seven data caveats are still open", f"""
<div class="flex" style="height:100%">
 <div class="col" style="flex:1">
  {H(1, "question", "Project definition (memory.md section 5)")}
  <table class="lg xl" style="font-size:23.5px"><tr><th>#</th><th>Question</th></tr>{q_rows}</table>
 </div>
 <div class="col" style="flex:1">
  {H(2, "warn", "Data caveats [db]")}
  <table class="lg xl" style="font-size:23.5px"><tr><th>Item</th><th>Why it matters</th></tr>{c_rows}</table>
 </div>
</div>""", """<b>Sources</b> [db] memory.md sections 3 (assumptions), 5 (open questions) and 8 (changelog flags, 28 Jul and 19 Sep 2026).""")

# ================================================================ 13 Next steps
S[13] = ("Next_steps", "Six actions would unblock the next round, starting with fixing the NH₃ throughput and the Singapore landfall", f"""
<div class="col" style="height:100%;gap:18px">
 <div class="flex" style="gap:22px;flex:1">
  {acard(1, "pin", "Fix the design inputs", "Agree Phase 1 NH₃ throughput and the Singapore landfall; then fill route, crossing, diameter and material in the matrix")}
  {acard(2, "chat", "Ask MHI for H-25 data on 100 % NH₃", "Simple- and combined-cycle efficiency on ammonia; then re-run P1 vs P2")}
 </div>
 <div class="flex" style="gap:22px;flex:1">
  {acard(3, "doc", "Verify the cracker data room", "Check converted licensor files against the PDFs; close the red-flagged gaps in the database")}
  {acard(4, "globe", "Close OEM queries", "IHI 28AGS-AM vs AGX date; HiMSEN stationary plans; NH₃ CAPEX premium from IHI, Wärtsilä and MHI")}
 </div>
 <div class="flex" style="gap:22px;flex:1">
  {acard(5, "calendar", "Replace assumed schedule durations", "Swap the assumed FEED, FID, EPC and commissioning durations for Gentari's schedule")}
  {acard(6, "pencil", "Get official brand assets", "Official typeface, vector logo and PowerPoint master from Gentari brand / comms")}
 </div>
</div>""", """<b>Basis</b> Recommendations by the authoring team, derived from the open items on slide 12 and memory.md sections 3 and 5 [db]. No new figures on this slide.""")

# ================================================================ write
for n, (name, title, body, src) in S.items():
    (OUT / f"slide{n:02d}_{name}.html").write_text(page(n, title, body, src), encoding="utf-8")
if CLEAN:
    (HERE / "notes.json").write_text(json.dumps(NOTES, ensure_ascii=False, indent=1), encoding="utf-8")
print("wrote", len(S), "slides to", OUT)
