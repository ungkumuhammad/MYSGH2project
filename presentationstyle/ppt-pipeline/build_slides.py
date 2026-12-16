"""MYSGH2 deck builder: slide content as HTML (1920 x 1080), one S[n] per slide.  EXAMPLE CONTENT: replace S[...] for a real deck.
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
FOOT = "MYSGH2 example deck"          # footer on the tagged drafts only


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

# ================================================================ 1 Example: chain diagram + contents
# Content below is taken from CLAUDE.md sections 1-2 (project value chain, no numbers).
chain = ARROW
chain += box(0, 40, 190, 96, "Green NH₃", "imported by sea")
chain += arrow(192, 88, 226, 88)
chain += box(230, 40, 170, 96, "Jetty", "unloading", "#FFFFFF", "#60269E")
chain += arrow(402, 88, 436, 88)
chain += box(440, 40, 190, 96, "NH₃ storage", "refrigerated", "#FFFFFF", "#60269E")
chain += arrow(632, 88, 666, 88)
chain += box(670, 40, 170, 96, "Cracker", "NH₃ → H₂ + N₂", "#60269E", "#60269E", "#FFFFFF")
chain += arrow(842, 88, 876, 88)
chain += box(880, 40, 210, 96, "H₂ pipeline", "to Singapore", "#00C8E8", "#00C8E8", "#0F1729")
S[1] = ("Agenda", "Example slide: the project chain runs from the ammonia jetty to a hydrogen pipeline, and every number carries its origin", f"""
<div class="flex" style="height:100%">
 <div class="col" style="width:1100px;gap:16px">
  {H(1, "route", "Where this deck sits in the MYSGH2 chain")}
  <svg width="1100" height="176" viewBox="0 0 1100 176" data-native="1" font-family="Carlito,Calibri">{chain}</svg>
  <div class="panel" style="padding:20px 28px">
   <div style="font-size:30px;font-weight:700;color:#60269E;margin-bottom:10px">This deck addresses:</div>
   <ul class="big">
    <li style="font-size:24px;margin-bottom:7px;padding-left:28px">What happens at <b>each asset</b> on the MMHE site <span class="muted">[db]</span></li>
    <li style="font-size:24px;margin-bottom:7px;padding-left:28px">How the <b>pipeline permutations</b> are compared <span class="muted">[db]</span></li>
    <li style="font-size:24px;margin-bottom:0;padding-left:28px">What we <b>do not know yet</b> <span class="muted">[gap]</span></li>
   </ul>
  </div>
 </div>
 <div class="col" style="flex:1">
  <div class="card" style="flex:1;padding:22px 24px">
   <div class="h"><span class="num">2</span>Contents</div>
   <table style="font-size:21px">
    <tr><th style="width:64px">Part</th><th>Topic</th><th style="width:96px">Slides</th></tr>
    <tr><td class="b">A</td><td><b>Example section</b><br><span class="muted">Cracking energy, open items</span></td><td>2–3</td></tr>
   </table>
  </div>
 </div>
</div>""", """<b>Sources</b> [db] MYSGH2project CLAUDE.md sections 1–2 (value chain, assets, site). This slide has no figures. <b>Tags on every slide:</b> [db] our data · [web] internet · [calc] our calculation · [team] team input · [ph] placeholder · [gap] not known yet.""")

# ================================================================ 2 Example: native chart + KPI tiles
S[2] = ("Cracking_energy", "Example slide: today's ammonia crackers need 1.3 to 2.0 times the theoretical minimum energy, so cracker efficiency is a cost lever", f"""
<div class="flex" style="height:100%">
 <div class="col" style="flex:1.1">
  {H(1, "chart", "Cracking energy, MWh per tonne NH₃")}
  <div class="card" style="padding:12px 14px">{chart_svg("crack_energy", 900, 380)}</div>
  <div class="muted small">Theoretical minimum 0.88 · current crackers 1.17–1.76 [db]</div>
 </div>
 <div class="col" style="flex:1">
  {H(2, "flame", "What it means")}
  {kpi("flame", "≈ 46 kJ/mol", "endothermic cracking heat per mol NH₃ [db]")}
  {kpi("gear", "700–900 °C", "industrial cracking temperature [db]")}
  {kpi("drop", "17.8 wt%", "hydrogen content of NH₃ [db]")}
  {icall("question", "<b>Which licensor and cracker size?</b> Not decided yet [gap]")}
 </div>
</div>""", """<b>Sources</b> [db] MYSGH2project CLAUDE.md section 5 (reaction heat ≈ 46 kJ/mol NH₃; 700–900 °C; theoretical minimum ≈ 0.88 MWh/t NH₃; current crackers ≈ 1.17–1.76 MWh/t NH₃; 17.8 wt% H₂); public literature values for first-pass sizing, not vendor data. Ratio 1.17/0.88 = 1.33 and 1.76/0.88 = 2.0 [calc].""")

# ================================================================ 3 Example: table with gaps
rows = [("Cracker licensor and basis of design", "Vendor / licensor package", "[gap]"),
        ("Pipeline route and landfall", "Permutation matrix in memory.md", "[gap]"),
        ("Hydrogen purity spec at the Singapore offtake", "Offtaker", "[gap]")]
body_rows = "".join(f"<tr><td class='b'>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in rows)
S[3] = ("Open_items", "Example slide: three items are still open and each has a named owner for the answer", f"""
{H(1, "check", "Open items")}
<table style="font-size:22px">
 <tr><th>Item</th><th style="width:420px">Who can answer</th><th style="width:220px">Status</th></tr>
 {body_rows}
</table>""", """<b>Sources</b> [db] MYSGH2project memory.md open questions. Statuses are [gap]: on the drafts they show as red GAP chips, in the clean deck they read "TBC" / "Not stated".""")

# ================================================================ write
for n, (name, title, body, src) in S.items():
    (OUT / f"slide{n:02d}_{name}.html").write_text(page(n, title, body, src), encoding="utf-8")
if CLEAN:
    (HERE / "notes.json").write_text(json.dumps(NOTES, ensure_ascii=False, indent=1), encoding="utf-8")
print("wrote", len(S), "slides to", OUT)
