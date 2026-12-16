# PowerPoint pipeline and working style (ported from the Taurus repo)

> How Gentari decks are developed in this repo. Ported on 2026-12-16 from `taurusgentari`
> (`Shipping-Briefing-Pack/`, `Terminal-Storage-Cracker-Briefing-Pack/`, `Handover-Pack/`), where the user approved it
> on several packs. **Visual identity:** [`../Brand.md`](../Brand.md) (Purple `#60269E`, Cyan `#00C8E8`).
> **Content rules:** root [`CLAUDE.md`](../../CLAUDE.md) section 7 (No-Fabrication Rule).
>
> This folder is a **starter kit with example content only** (3 slides built from `CLAUDE.md` sections 1-2 and 5).
> It contains no new MYSGH2 analysis. For a real deck, copy it (e.g. `<topic-folder>/<deck-name>/`), keep the
> engine files, and rewrite the slide content.

## Files

| File | Role | Edit for a new deck? |
|---|---|---|
| `build_slides.py` | **Slide content.** One `S[n] = (name, title, body_html, sources)` per slide, plus helpers (`H`, `card`, `box`, `arrow`, `chart_svg`) | **Yes**: rewrite `S[...]` |
| `deck.config.json` | Output file name, deck title, PowerPoint sections, native chart data | **Yes** |
| `slides.css` | House style: 1920 x 1080, Calibri, Purple titles / table headers, Cyan accents, 1 px boxes, source-tag chips | No |
| `icons.py` | Line-icon set (Purple stroke, Cyan accent): `ico`, `badge`, `kpi`, `ihead`, `icall`, `ico_at`. Add icons to `_I` | Add icons as needed |
| `render_png.js` | HTML to PNG at 1920 x 1080, with an overflow check (`<-- CHECK`) | No |
| `extract_layout.js` | Reads each clean slide in Chromium and dumps native shapes / text / tables / lists; icons and curves become PNGs | No |
| `build_pptx.js` | `layout.json` to `.pptx` (pptxgenjs); sections, notes, native charts from `deck.config.json` | No |
| `calc.py`, `basis.md` | Audit trail: every CALC with working; every DB / WEB / TEAM / PH / GAP item | **Yes**: one set per deck |
| `logos/gentari-logo.png` | Gentari lockup (raster taken from a Taurus deck, **not an official vector**; see `../Brand.md`) | Use via `<img src="../logos/gentari-logo.png">` |
| `PNG/`, `MYSGH2_Example_Deck.pptx` | Example output (tagged review PNGs; clean PowerPoint) | Regenerate |

`html/`, `html_clean/`, `img/`, `layout.json`, `notes.json` are regenerable and git-ignored.

## The user's way of working (follow it for every deck)

1. **Plan first.** Propose the deck **slide by slide in chat** (each title as a full-sentence message, content, data origin per slide) and **wait for review**.
2. **PNG drafts first**, reviewed one slide at a time when the user asks; later the user may ask for the rest at once.
3. **Mark data origin on the draft** with chips: **DB** our repo · **WEB** internet · **CALC** our calculation · **TEAM** user / team input · **PH** placeholder or teaching example · **GAP** not known. A source strip sits at the bottom of every draft slide.
4. **Lively, not text-heavy.** Icons, equipment / process drawings, KPI tiles, charts, tables. ("Jangan sedih-sedih": do not make it dull.)
5. **No cover slide** unless asked (the user makes the cover).
6. **Final = clean PowerPoint.** After approval: no tags, no source strip, no footer; gaps reworded in plain language ("Not stated", "(TBC)", "(example)"); **sources and working move to each slide's speaker notes**. The tagged PNGs stay as the audit trail.
7. **Titles are full-sentence messages** (the takeaway), not topic labels.
8. Repo rules still apply: no fabricated numbers; keep units SI-first and state LHV / HHV; ranges plus basis when uncertain; record assumptions and decisions in `memory.md`.
9. **Spelling:** Gentari.

## Build commands

```bash
cd presentationstyle/ppt-pipeline            # or your copy of it
python3 build_slides.py                      # tagged drafts   -> html/
NODE_PATH=$(npm root -g) node render_png.js  # PNG review      -> PNG/  (prints "<-- CHECK" on overflow)
```

After the user approves the PNGs, build the clean deck:

```bash
python3 build_slides.py --clean              # -> html_clean/ + notes.json (sources in speaker notes)
NODE_PATH=$(npm root -g) node extract_layout.js    # -> layout.json, img/
NODE_PATH=<dir with pptxgenjs + jszip>:$(npm root -g) node build_pptx.js <pptx-skill>/scripts/apply_theme.js
```

- Playwright and Chromium are preinstalled in the cloud container (`npm root -g` holds `playwright`). `pptxgenjs` and `jszip` are **not**: `npm install pptxgenjs jszip` in a scratch directory outside the repo and point `NODE_PATH` there.
- `<pptx-skill>` is the pptx skill folder (here `/mnt/skills/public/pptx`); its `scripts/apply_theme.js` sets the Gentari theme (Calibri, accent1 Purple, accent2 Cyan).
- QA: `python3 <pptx-skill>/scripts/office/validate.py deck.pptx`; render with `<pptx-skill>/scripts/office/soffice.py --headless --convert-to pdf` then `pdftoppm -png`, and **look at every slide**.

## How content maps to PowerPoint objects

- Text, bullet lists, tables, cards, chips, chevrons and lines are **native and editable**.
- `<svg data-native="1">`: rect / line / circle / text become native shapes (use `box()` and `arrow()`); anything else in the SVG becomes a picture layer under them.
- `<svg data-chart="NAME">` (from `chart_svg("NAME", w, h)`) is drawn as bars on the PNG draft and replaced by a **native PowerPoint chart** built from `deck.config.json["charts"]["NAME"]`: one data source for both.
- Icons and freeform curves (hulls, boiling lines, pipe bends) are transparent PNG pictures.
- `deck.config.json["sections"]` = `[[first slide no., "Section name"], ...]` -> PowerPoint sections.
- Clean-mode wording of gaps: `CLEAN_SUBS` and `clean()` in `build_slides.py`.
- Chips in the source (`[db]`, `[gap]` ...) are stripped automatically in the clean deck; do **not** hand-write chip HTML.

## New deck checklist

1. Copy this folder; rename the PPTX in `deck.config.json`; set `sections` and `charts`.
2. Replace `S[...]` in `build_slides.py`; write `calc.py` and `basis.md` as you go (every number, with origin).
3. Draft PNGs; fix every `<-- CHECK`; review with the user.
4. Clean build; validate; render and inspect every slide; put the final `.pptx` in the deck folder.
5. Update `memory.md` (decision, slide list, open questions) in the same change.

## Provenance

Pipeline: `taurusgentari` commit history of `Shipping-Briefing-Pack/` (2026-11-24), `Terminal-Storage-Cracker-Briefing-Pack/` (2026-11-25), `Handover-Pack/` (2026-12-02), adapted from `Technical DD/Vopak/slides/` (2026-11-18). Changes in this port: Taurus-specific text, charts, sections and logos removed; deck settings moved to `deck.config.json`; `chart_svg()` added so PNG and PowerPoint charts share one data source; example content rewritten from this repo's `CLAUDE.md`.
