# Deck basis: sources and calculations (template)

> Audit trail for a deck built with this pipeline. One file per deck folder. Copy, then replace the example rows.
> Rule: every figure on a slide is DB, WEB, CALC (working in `calc.py`), TEAM, or a stated assumption (also in `memory.md`); otherwise it is a GAP. (`CLAUDE.md` section 7)

**Final deliverable:** `<Deck_Name>.pptx` (clean, editable, sources in speaker notes). **Review version:** `PNG/` (tagged).
**Rebuild PNGs:** `python3 build_slides.py && NODE_PATH=$(npm root -g) node render_png.js`
**Rebuild PowerPoint:** see `README.md` section "Build commands".

Tags: **DB** our repositories · **WEB** internet · **CALC** our working · **TEAM** team input · **PH** placeholder / teaching example · **GAP** unknown.

## 1. Our database (DB)

| Source | Location | Used for | Slides |
|---|---|---|---|
| Project baseline, value chain and technical reference data | `CLAUDE.md` sections 1-2, 5 | Chain diagram; cracking energy, reaction heat, temperature, H₂ content (example deck) | 1, 2 |

## 2. Internet sources (WEB)

| ID | Source and URL | Date retrieved | Used for | Slides |
|---|---|---|---|---|
| (none in the example deck) | | | | |

## 3. Team input (TEAM) and placeholders (PH)

| Item | Who / when | Slides |
|---|---|---|
| (none) | | |

## 4. Gaps (GAP)

| Gap | Who can answer | Slides |
|---|---|---|
| Cracker licensor and basis of design | Vendor / licensor package | 3 |
| Pipeline route and landfall | Permutation matrix, `memory.md` | 3 |
| H₂ purity spec at the Singapore offtake | Offtaker | 3 |
