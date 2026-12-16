# Core SPY + satellite — results (run 2026-11-22)

Pre-registered in `coresat-preregistration.md` (saved to OneDrive before the run). Satellite = next-version package P20
(breakouts + earnings-day gaps, original stop + Stage 4, 20 positions, idle SPY); monthly rebalance to target.

## Verdict: ❌ no mix passes either goal — every mix ≈ 100% SPY

| | 2005–16 CAGR | Max DD | 2017–25 CAGR | Max DD | 2026 (context) | Max DD 2026 |
| --- | --- | --- | --- | --- | --- | --- |
| **SPY 100%** | **7.47%** | −55.2% | **14.94%** | −33.7% | +15.3%* | −8.9% |
| Satellite alone (P20) | 8.13% | −55.8% | 11.29% | −39.8% | +29.3%* | −20.0% |
| **C90** (90 / 10) | 7.58% | −54.9% | 14.64% | −33.9% | +16.8%* | −8.6% |
| **C80** (80 / 20) | 7.68% | −54.6% | 14.33% | −34.0% | +18.3%* | −8.4% |
| **C70** (70 / 30) | 7.77% | −54.3% | 14.01% | −34.2% | +19.8%* | −8.6% |
\* 2026 figures are annualized over Jan 2 – Oct 23 (context only — 2026 was already used on 11/22).

**Goal A (beat SPY):** fails — behind SPY in 2017–25 (−0.3 to −0.9 pts a year); bootstrap 27–28% (80% needed).
**Goal B (smoother ride):** fails — drawdowns within 1 point of SPY's in both periods (3 points smaller needed).

## Scorecard (3 numbers)
| | Gap to SPY dev / val | Avg R per trade (satellite) dev / val | Worst drop dev / val |
| --- | --- | --- | --- |
| C80 | +0.2 / −0.6 pts | +0.92R / +0.72R | −54.6% / −34.0% (SPY −55.2% / −33.7%) |

## Important caveat found during this run: order luck is large
The satellite's 2017–25 result depends heavily on which same-day signals fill the 20 slots: across 10 random orders it ranged
from **7.1% to 16.4% a year**. The "median" of 10 sits between 9.6% and 13.2%, which is why this run (11.3%) and the package
report (13.2%) differ. Checked: no look-ahead — the market gate and all 15 indicators are identical whether or not 2026 data is
loaded. Every package/satellite number should be read as roughly ±3 points.

## What it means
- A 10–30% satellite barely moves the account away from SPY — the satellite's moves are too similar to the market's (it holds
  SPY when idle and buys stocks in uptrends), so it neither adds return nor cuts drawdown.
- Core + satellite is a **safe way to run Signal Desk with real money** (results ≈ SPY whatever happens), but in the tests so far
  it is not an improvement over 100% SPY.
- 2026 (context): the package satellite did well (+29% annualized) and the mixes beat SPY by 1.5–4.5 pts — one partial year,
  already-used data, and opposite to the 11/22 earnings-gap-only holdout. Not evidence either way.
Live app unchanged (frozen to Jan 29, 2027).
