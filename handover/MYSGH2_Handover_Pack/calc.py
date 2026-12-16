"""Every CALC figure in the MYSGH2 handover pack, with working. Run: python3 calc.py
Inputs carry their origin (DB = repo file). No new inputs are introduced in this deck (CLAUDE.md section 7).
"""
print("== Slide 2: LBC cracking fee per month (DB: Licensor/technip-offer-lbc-tolling.md) ==")
annual_fee_eur = 50_000_000
print(f"{annual_fee_eur} / 12 = {annual_fee_eur/12:,.0f} EUR/month (source states 4,167,000)")

print("\n== Slide 7: 6F.03 implied simple-cycle efficiency and combined-cycle uplift ==")
# DB: AWS/research_OEM/DECK_combined_cycle_GT_vs_GE_100MW_datacenter.md; memory.md changelog 2026-07-28 (8)
sc_mw, cc_mw, cc_eff = 88, 135, 57.0        # 6F.03: 88 MW SC, 135 MW 1x1 CC, >57 % CC (same fuel input)
sc_eff = cc_eff * sc_mw / cc_mw
print(f"SC eff = {cc_eff} x {sc_mw}/{cc_mw} = {sc_eff:.1f} %  -> uplift {cc_eff - sc_eff:.1f} pts")
eng_sc, eng_cc = 48.9, 54.0                 # Wartsila 34SG 48.9 % SC; Flexicycle >54 % (NG)
print(f"Engine uplift = {eng_cc} - {eng_sc} = {eng_cc - eng_sc:.1f} pts")

print("\n== Slide 7: 100 MW NH3 block as share of the 650 ktpa reference stream ==")
for k in (282, 332):                        # DB: 100 MW deck source, 282-332 ktpa
    print(f"{k} / 650 = {k/650:.0%}")

print("\n== Slide 6: NH3 fuel at 50 MWe, 90 % CF (7,884 h), NH3 LHV 18.6 MJ/kg ==")
# DB: NH3_gas_turbine_vs_gas_engine_comprehensive_comparison.md section 3
for eff in (0.46, 0.475, 0.49, 0.50, 0.51):
    kt = 50 * 7884 * 3600 / 18.6 / eff / 1e6
    print(f"eff {eff:.3f}: {kt:.0f} ktpa")

print("\n== Slide 3: turbine gap behind P1 vs P2 ==")
print(f"H2 H-class ~64 % vs NH3 H-25 CC ~51 % -> gap {64-51} pts (DB: memory.md section 4)")
