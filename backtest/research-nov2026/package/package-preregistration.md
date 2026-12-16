# Next-version package vs SPY — pre-registration (locked 2026-11-22, before any run)

Combines the individually tested winners into one system and asks the only question that matters: does it beat SPY?
Playbook §0: development 2005–16, validation 2017–25, **2026 sealed**. EODHD all-US incl. delisted (5,671 stocks),
earnings dates from SEC 8-K Item 2.02 (both runs, 4,503 stocks), Round 8 costs, eligibility ≥ $5 and ≥ $20M/day.

## The package (fixed)
- **Entries:** (a) breakouts (live rules: close above pivot, ≥ 1.4× volume, ≤ 5% above pivot, live market gate) and
  (b) earnings-day gaps (T5 rule: earnings filing that day or the session before, open ≥ 4% up, ≥ 2× volume, close in upper
  half, above 50- and 200-day, gate not CORRECTION/UNKNOWN; stop = max(gap-day low, close × 0.92)).
- **Exits:** original stop (never moved) + Stage 4 exit. **No** 7.5% loss rule (redundant, 11/22). **No** +20% profit taking (hurts, 11/22).
- **Same-day order:** earnings gaps first, then breakouts; random within each group. Median of 10 random orders.
- **Idle money in SPY.** One position per stock at a time.

## Candidates (3, Holm-corrected)
| ID | Positions | Risk per trade | Max per position |
| --- | --- | --- | --- |
| P10 | 10 | 1% | 20% |
| P20 | 20 | 0.5% | 10% |
| P30 | 30 | 0.33% | 6.7% |
Reported for context only (not judged): breakouts-only and earnings-gaps-only at the same three sizes.

## Pass bar (all must hold, vs SPY total return)
1. CAGR beats SPY in development **and** validation.
2. Validation monthly block bootstrap: ≥ 80% above zero and Holm-adjusted p < 0.05.
3. Max drawdown no worse than SPY's + 5 points, each period.
4. Still beats SPY in validation at 0.20%/side costs.
5. Trade level: development mean R > 0 with 95% clustered interval above zero; validation mean R > 0.

If a candidate passes all five → candidate for the one-time 2026 check, then the Jan 29 review. If none passes → the package
is reported as-is (with its gap to SPY) and the core SPY + satellite test uses the best one as the satellite.
Live app unchanged (frozen to Jan 29, 2027).
