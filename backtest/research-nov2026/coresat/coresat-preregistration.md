# Core SPY + satellite — pre-registration (locked 2026-11-22, before any run)

Rule register item (Nov 30): "Core SPY + satellite". Question: does putting most of the money in SPY and a slice in the
Signal Desk system give SPY's return with smaller drops — or better — compared with 100% SPY?

## Satellite (fixed)
The next-version package from `package-latest.md`, choosing the size by **development results only**: **P20** (20 positions,
0.5% risk, max 10% per position; breakouts + earnings-day gaps, original stop + Stage 4 exit, no 7.5% rule, no profit taking,
earnings gaps first, idle money in SPY). Median of 10 random same-day orders (the same equity curve as the package report).

## Core + satellite mixes
| ID | SPY core | Satellite |
| --- | --- | --- |
| C90 | 90% | 10% |
| C80 | 80% | 20% |
| C70 | 70% | 30% |
Rebalanced back to target on the first trading day of each month; 0.07% cost on the traded fraction.
Periods: development 2005–16, validation 2017–25. 2026 is reported as context only (already used for the 11/22 holdout).

## Pass — two separate goals (Holm over 3 mixes for goal A)
- **Goal A, beat SPY:** CAGR above SPY in both periods, and validation bootstrap ≥ 80% above zero with Holm p < 0.05.
- **Goal B, smoother ride:** CAGR no more than 0.5 pts a year below SPY in both periods, AND max drawdown at least 3 points
  smaller than SPY's in both periods.
A mix "passes" if it meets A or B. Scorecard reported for every mix: gap to SPY, average R per trade (satellite), worst drop.
Live app unchanged (frozen to Jan 29, 2027).
