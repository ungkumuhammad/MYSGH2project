# VLSFO-to-Brent Coefficient (2020 – Oct 2026) — for NH₃ contract price formula

*Prepared 2026-12-07. Purpose: derive the coefficient **K** linking VLSFO ($/t)
to Brent ($/bbl), for use in an ammonia price formula indexed to Brent or VLSFO.
No-Fabrication Rule applies: every input is sourced, flagged, or calculated
from shown inputs.*

## 1. Definition

```
K  = VLSFO [USD/t] ÷ Brent [USD/bbl]      (≈ 7.8 → "1 $/bbl Brent ≈ 7.8 $/t VLSFO")
1/K = Brent [USD/bbl] ÷ VLSFO [USD/t]     (≈ 0.128 — same relationship, inverted)
```

**Why the series starts in 2020, not 2019:** VLSFO (0.5 % S) only became the
mainstream bunker grade when the IMO 2020 sulphur cap took effect on
1 Jan 2020. Before that, bunker prices were HSFO (3.5 % S), so 2019 has no
comparable VLSFO series.

## 2. Inputs

**Brent:** monthly average Europe Brent spot, FOB (FRED series `MCOILBRENTEU`,
from EIA). Raw file: [`FRED_MCOILBRENTEU_monthly.csv`](./FRED_MCOILBRENTEU_monthly.csv)
(downloaded 2026-12-07; last month in the file is Nov-2026). The annual figures
are the mean of the 12 monthly values.

**VLSFO:** Ship & Bunker (S&B) average prices: the Singapore average and the
G20-VLSFO index, which averages 20 major ports.
⚠️ **Provenance caveat:** S&B pages refused direct fetch from this environment
(HTTP 403). The values below come from S&B article text as returned by web
search, not read from the pages themselves. Check them against an S&B or
Platts subscription before using them in the contract.

## 3. Annual coefficient

| Year | VLSFO (USD/t) | Series | Brent (USD/bbl) | **K** | 1/K |
|---|---|---|---|---|---|
| 2020 | 374 | G20 (S&B; another S&B article gives 376) | 41.76 | **8.96** | 0.112 |
| 2021 | 544 | G20 (S&B) | 70.68 | **7.70** | 0.130 |
| 2022 | 809 | Singapore (S&B) | 100.78 | **8.03** | 0.125 |
| 2023 | 638 | G20 (S&B); Singapore annual figure not found | 82.47 | **7.74** | 0.129 |
| 2024 | 610 | Singapore (S&B annual analysis, secondary citation) | 80.53 | **7.58** | 0.132 |
| 2025 | 507.5 | Singapore (S&B annual analysis) | 69.10 | **7.34** | 0.136 |

For reference, G20 K is 8.23 in 2022 (829.5) and 7.77 in 2024 (626). The
Singapore K runs about 0.2 below G20 in the years where both exist.

## 4. Monthly coefficient, Singapore (Dec-2024 → Oct-2026)

| Month | VLSFO SG | Brent | K |
|---|---|---|---|
| 2024-12 | 551.5 | 73.86 | 7.47 |
| 2025-04 | 502 | 68.13 | 7.37 |
| 2025-05 | 511 | 64.45 | 7.93 |
| 2025-07 | 524 | 71.04 | 7.38 |
| 2025-09 | 491 | 67.99 | 7.22 |
| 2025-10 | 463 | 64.54 | 7.17 |
| 2026-03 | 920 | 103.13 | 8.92 |
| 2026-04 | 776 | 117.29 | 6.62 |
| 2026-05 | 825 | 107.14 | 7.70 |
| 2026-06 | 753 ⚠️ | 85.40 | 8.82 |
| 2026-07 | 755 | 83.76 | 9.01 |
| 2026-08 | 822 | 91.08 | 9.03 |
| 2026-09 | 870 | 114.16 | 7.62 |
| 2026-10 | 929 | 123.93 | 7.50 |

⚠️ For June 2026, the S&B June report says 753 but the July report cites 728,
which would give K = 8.52. The 2025 months shown are the "year-earlier"
figures quoted in the 2026 S&B monthly reports. Jan, Feb and Nov 2026 were not
found.

**Regression on the 14 monthly points:**
`VLSFO = 7.50 × Brent + 30.3`, R² = 0.83. Through the origin, the slope is 7.83.

## 5. Result

| Statistic | K (USD/t per USD/bbl) | 1/K |
|---|---|---|
| Mean of annual K, 2020–2025 | 7.89 | 0.127 |
| Mean of annual K, excl. 2020 COVID year | 7.68 | 0.130 |
| Pooled 2020–2025 (ΣVLSFO ÷ ΣBrent) | 7.82 | 0.128 |
| Monthly Singapore mean (range) | 7.84 (6.62 – 9.03), σ 0.78 | 0.128 |
| Monthly OLS slope + intercept | 7.50 + 30.3 USD/t | — |

**Recommended contract value: K ≈ 7.8** (pooled, which is the same as the
through-origin regression). Reasonable sensitivity band: **7.3 – 8.3** (the
2025 Singapore low to the 2022 G20 high, excluding 2020).

Points to note:
- **2020** has K ≈ 9. Brent collapsed in the COVID year while the new VLSFO
  grade held a premium.
- **2026** monthly K swings from 6.6 to 9.0 during the Hormuz disruption.
  VLSFO lags Brent's spikes and falls (e.g. April 2026: Brent rose to 117,
  VLSFO fell to 776). Use a **3-month average, lagged** reference in the
  contract to smooth this out.

## 6. Coefficient in USD/t NH₃-equivalent (energy basis)

The VLSFO price is restated per tonne of NH₃ that carries the same energy:
`VLSFO_NH3e [USD/tNH₃e] = VLSFO [USD/t] × E`, where E = LHV NH₃ / LHV VLSFO =
18.6 / 41.0 = **0.4537 t VLSFO per t NH₃e** (LHVs: CLAUDE.md §5;
[S&B methodology](https://shipandbunker.com/about/about-sb-prices)).

```
K_NH3e = VLSFO_NH3e [USD/tNH₃e] ÷ Brent [USD/bbl]
```

| Year | VLSFO (USD/t) | **VLSFO (USD/tNH₃e)** | Brent (USD/bbl) | **K_NH3e** |
|---|---|---|---|---|
| 2020 | 374 (G20) | 169.7 | 41.76 | **4.06** |
| 2021 | 544 (G20) | 246.8 | 70.68 | **3.49** |
| 2022 | 809 (SG) | 367.0 | 100.78 | **3.64** |
| 2023 | 638 (G20) | 289.4 | 82.47 | **3.51** |
| 2024 | 610 (SG) | 276.7 | 80.53 | **3.44** |
| 2025 | 507.5 (SG) | 230.2 | 69.10 | **3.33** |

| Month (SG) | VLSFO (USD/t) | VLSFO (USD/tNH₃e) | Brent | K_NH3e |
|---|---|---|---|---|
| 2024-12 | 551.5 | 250.2 | 73.86 | 3.39 |
| 2025-04 | 502 | 227.7 | 68.13 | 3.34 |
| 2025-05 | 511 | 231.8 | 64.45 | 3.60 |
| 2025-07 | 524 | 237.7 | 71.04 | 3.35 |
| 2025-09 | 491 | 222.7 | 67.99 | 3.28 |
| 2025-10 | 463 | 210.0 | 64.54 | 3.25 |
| 2026-03 | 920 | 417.4 | 103.13 | 4.05 |
| 2026-04 | 776 | 352.0 | 117.29 | 3.00 |
| 2026-05 | 825 | 374.3 | 107.14 | 3.49 |
| 2026-06 | 753 ⚠️ | 341.6 | 85.40 | 4.00 (3.87 if 728) |
| 2026-07 | 755 | 342.5 | 83.76 | 4.09 |
| 2026-08 | 822 | 372.9 | 91.08 | 4.09 |
| 2026-09 | 870 | 394.7 | 114.16 | 3.46 |
| 2026-10 | 929 | 421.4 | 123.93 | 3.40 |

| Statistic | **K_NH3e (USD/tNH₃e per USD/bbl)** |
|---|---|
| Pooled 2020–2025 (recommended) | **3.55** |
| Mean of annual K, 2020–2025 / excl. 2020 | 3.58 / 3.48 |
| Monthly SG mean (range), σ | 3.56 (3.00 – 4.09), 0.36 |
| Monthly OLS | `VLSFO_NH3e = 3.40 × Brent + 13.7` |
| Sensitivity band (K 7.3 – 8.3) | 3.31 – 3.77 |

Worked values (K_NH3e = 3.55): at Brent 60 / 80 / 100 USD/bbl, the
VLSFO-parity NH₃ price is ≈ 213 / 284 / 355 USD/tNH₃e.

## 7. Applying it to the ammonia price formula

```
P_NH3 [USD/t] = α × 3.55 × B̄(3-mo avg, lagged) + C
```

α is the negotiated share of oil exposure, and C carries the green premium and
the cost-recovery constant. See `memory.md` for why the premium belongs in C
and not in the slope.

## 8. Sources

- FRED / EIA, Brent spot `MCOILBRENTEU`: https://fred.stlouisfed.org/series/MCOILBRENTEU
- S&B, 2021 G20 average up 46 % (2020 = 374, 2021 = 544): https://shipandbunker.com/news/world/274928-average-vlsfo-bunker-price-rises-46-in-2021-vlsfohsfo-spread-widens-92
- S&B, HSFO 2019 vs VLSFO 2020 (2020 G20 = 376): https://shipandbunker.com/news/world/446768-bunker-price-comparison-hsfo-in-2019-vs-vlsfo-in-2020
- S&B, Singapore 2022 (809; G20 829.50): https://shipandbunker.com/news/apac/608655-sb-analysis-singapore-2022-bunker-sales-slip-to-three-year-low
- S&B, annual averages 2024 (G20 626 vs 638 in 2023): https://shipandbunker.com/news/world/424013-annual-average-bunker-price-at-key-hubs-mostly-flat-in-2024
- Shipfinex citing S&B, Singapore 2024 = 610: https://www.shipfinex.com/blog/marine-fuel-bunkering
- S&B, Singapore 2024 (Dec-24 = 551.50): https://shipandbunker.com/news/apac/890847-analysis-singapore-2024-bunker-sales-jump-to-record-high
- S&B, Singapore 2025 (507.5): https://shipandbunker.com/news/apac/456201-analysis-singapore-annual-bunker-sales-reach-new-record-high-in-2025
- S&B Singapore monthly 2026 reports: [Apr](https://shipandbunker.com/news/apac/474887-analysis-singapore-bunker-sales-drop-to-14-month-low-in-april), [May](https://shipandbunker.com/news/apac/492322-analysis-singapore-may-bunker-sales-drop-74-on-the-year), [Jun](https://shipandbunker.com/news/apac/241396-analysis-singapore-june-bunker-sales-up-17-on-year-as-hsfo-sales-jump), [Jul](https://shipandbunker.com/news/apac/468908-analysis-singapore-bunker-sales-rose-to-four-month-high-in-july), [Aug](https://shipandbunker.com/news/apac/537117-analysis-singapore-bunker-sales-continue-at-record-pace-despite-hormuz-crisis), [Sep](https://shipandbunker.com/news/apac/640099-analysis-singapore-bunker-sales-exceed-last-years-nine-month-record), [Oct](https://shipandbunker.com/news/apac/168254-analysis-singapore-october-bunker-sales-hit-2026-as-monthly-calls-for-bunkers-pass-4000)
