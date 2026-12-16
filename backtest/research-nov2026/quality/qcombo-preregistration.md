# Quality / value ingredients + combination — pre-registration (locked 2026-11-22, before the data arrives)

Companion to `quality-preregistration.md`. Question (Tony): could a mix of the investors' individual ingredients beat any one
investor's whole recipe? Same data, eligibility, point-in-time rules, costs and portfolio engine as the quality test.
Development 2011–2016 · validation 2017–2025 · 2026 not used.

## Ingredients (direction fixed in advance)
| Ingredient | Better = | Source |
| --- | --- | --- |
| ROE | higher | Buffett |
| Debt/Equity | lower | Buffett, Graham |
| P/E (EPS > 0) | lower | Buffett, Graham, Lynch |
| P/B (equity > 0) | lower | Graham |
| EPS growth (both years > 0) | higher | Lynch |
| PEG | lower | Lynch |
| Earnings consistency (EPS > 0 in each of last 3 fiscal years) | yes | Graham |
| Trend (close > 200-day and 50-day > 200-day) | yes | trend filter |

## Step 1 — which ingredients work? (development 2011–16 ONLY)
Each month, among eligible stocks with the ingredient available: equal-weight next-month return of the best fifth minus the worst
fifth (for yes/no ingredients: "yes" group minus "no" group). An ingredient is **kept** if, in development, its average monthly
spread is positive with t ≥ 2.0 (monthly observations) **and** positive in at least 4 of the 6 calendar years.

## Step 2 — the combination (fixed from Step 1, no tuning)
Composite score = equal-weight average of the kept ingredients' monthly percentile ranks (yes/no = 1 or 0; missing = 0.5).
Each month buy the top 20 by composite, equal weight, rest in SPY (same engine as the quality test). If no ingredient is kept,
no combination is built and that is the result.

## Step 3 — judge once on validation 2017–25
Same 5-item pass bar as the quality test (beat SPY in 2011–16 and 2017–25; bootstrap ≥ 80% with p < 0.05 — single candidate, no
Holm needed; drawdown ≤ SPY + 5; beats SPY at 0.20% costs; ahead in ≥ 60% of rolling 3-year windows). Also reported next to the
best of the six whole-style screens (information only).
Live app unchanged (frozen to Jan 29, 2027).
