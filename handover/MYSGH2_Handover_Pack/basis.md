# MYSGH2 handover pack: sources and calculations

> Audit trail for `MYSGH2_Handover_Pack` (13 slides, Jun to Dec 2026, built 2026-12-16 with `presentationstyle/ppt-pipeline/`).
> Rule: every figure on a slide is DB, WEB, CALC (working in `calc.py`), TEAM, or a stated assumption; otherwise GAP (`CLAUDE.md` section 7).
> **No new figures** were introduced in this deck: all values come from repo files listed below.

**Final deliverable:** `MYSGH2_Handover_Pack.pptx` (pending approval of the PNGs). **Review version:** `PNG/` (tagged).
**Rebuild PNGs:** `python3 build_slides.py && NODE_PATH=$(npm root -g) node render_png.js`

## 1. Our database (DB)

| Source | Used for | Slides |
|---|---|---|
| `CLAUDE.md` sections 1–2, 4 | Value chain, site, permutation variables | 1, 11 |
| `memory.md` sections 2–6, 8 | Dates, decisions, assumptions, permutation set, open questions, caveats | all |
| `Licensor/kbr`, `Licensor/Casale`, `Licensor/duiker` | Licensor technology, references, TRL | 2 |
| `Licensor/technip-offer-lbc-tolling.md` | 40 €/t terminal fee; €50 M/yr cracking fee for 100 ktpa (indicative, not binding) | 2 |
| `tolling/vtti`, `tolling/vopak`; `tcoedatabase/WIP_Ammonia_Cracker_Database.md` | Tolling benchmarks; database refresh, Casale CI 0.136 → 0 | 2 |
| `permutations/P1_vs_P2_well-to-wire_energy.md` (Rev 1) | 54.4 % vs 50.7 %; parity case 55 % vs 63 %; 16″, 15–20 barg; cracking 89–91 % | 3, 11 |
| `market_research/H2_CCGT_capex_market_study.md` | Capex ranges, IPP Renewed, Long Ridge, +195 %, +8.5 % | 4 |
| `AWS/research_OEM/50MW_datacenter_NH3_engine_vs_CCGT_matrix.md` | 50 MW matrix | 5 |
| `AWS/research_OEM/NH3_gas_turbine_vs_gas_engine_comprehensive_comparison.md` | IHI + GE Vernova, IM270, Keppel Jurong Island, N₂O 273×, 54 % vs 47.7 % | 6, 11 |
| `AWS/research_OEM/DECK_combined_cycle_GT_vs_GE_100MW_datacenter.md`; `NH3_powerplant_land_footprint_study.md`; infographic HTML | 6F.03 and Flexicycle figures; 282–332 ktpa; acres/MW | 7 |
| `AWS/power_generation/oem_surveys/*.md`; `AWS/comm_OEM/*.md` | Kertih demo, 18V28ADF, 31H2, 28AGS-AM, Wärtsilä 25 Ammonia, HiMSEN | 8, 9 |
| `AWS/research_OEM/ammonia_gas_engine_readiness_timeline_merged.png` | Embedded chart | 9 |
| `presentationstyle/Brand.md`, `ppt-pipeline/README.md` | Brand colours, pipeline steps | 10 |

## 2. Internet sources (WEB)

None used directly. Underlying web sources are cited inside the DB files above (e.g. the OEM surveys link each claim to a news item).

## 3. Calculations (CALC, see `calc.py`)

| Figure | Working | Slide |
|---|---|---|
| ≈ €4.17 M per month | 50,000,000 / 12 | 2 |
| ~13 pts turbine gap | 64 − 51 | 3 |
| 150–153 vs 156–166 ktpa | 50 MW × 7,884 h × 3.6 GJ/MWh ÷ 18.6 MJ/kg ÷ efficiency | 6 |
| 37.2 % implied SC; +19.8 pts; +5.1 pts | 57 × 88/135; 57 − 37.2; 54 − 48.9 | 7 |
| 43–51 % of 650 ktpa | 282/650; 332/650 | 7 |

## 4. Team input (TEAM) and placeholders (PH)

| Item | Who / when | Slides |
|---|---|---|
| 50 MW data-centre use case (firm NH₃ block, grid top-up) | User, 16 Jul 2026 (memory.md section 3) | 5 |
| Gentari pathway stages 1–4 (RFP, bilateral agreement, kickoff, pre-FEED) | User, 18 Sep 2026 | 9 |
| Gentari pathway stages 5–8 durations (FEED, FID, EPC, commissioning) | **PH**: assumed, industry-typical, not a Gentari schedule | 9 |

## 5. Gaps (GAP)

| Gap | Who can answer | Slides |
|---|---|---|
| MHI H-25 efficiency on 100 % NH₃ | MHI | 3, 12 |
| 100 % H₂ CCGT OEM / EPC quote; ASEAN benchmark | OEM / EPC | 4 |
| Data-centre demand, 100 %-clean date, grid terms | User / offtaker | 5 |
| NH₃ CAPEX premium (engine and turbine) | OEMs | 6, 12 |
| Kertih demo as a permitting precedent | Gentari / regulators | 8 |
| OEM web pages blocked by proxy | Re-open at source | 8 |
| IHI 28AGS-AM vs AGX naming and date | IHI | 9 |
| Official typeface, logo files, PowerPoint master; font choice | Gentari brand / comms | 10 |
| Singapore landfall, crossing, diameter of P0, material grade, cost columns | Project team (permutation study) | 11 |
| memory.md section 5 open questions (8 items) | Project team | 12 |
