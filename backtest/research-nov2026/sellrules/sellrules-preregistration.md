# Sell rules tested alone — pre-registration (locked 2026-11-22, before any run)

Rule register items due Nov 23: 7.5% loss rule · Stage 4 exit · take profit at +20% · Holdings: Stage 4 → cut half.
All have run inside every backtest but were never switched off one at a time. Playbook §0 method: development
2005–16, validation 2017–25, **2026 sealed**. EODHD all-US incl. delisted (5,671 stocks), Round 8 costs.

## Base (the next-version candidate)
Breakouts only, live market gate, **original stop** (Round 8 winner), 7.5% loss rule ON, Stage 4 exit ON, no profit taking.
Same signals for every variant — only the exit rule changes — so differences are compared trade by trade.

## Variants (one change each)
| ID | Change |
| --- | --- |
| S1 | 7.5% loss rule OFF (close ≤ entry × 0.925 → sell next open) |
| S2 | Stage 4 exit OFF (close < 200-day and 50-day < 200-day → sell next open) |
| S3 | both OFF (stop only) |
| S4 | take profit: first close ≥ entry +20% → sell **half** next open, rest rides (modelled as a blended exit price on the final exit day) |
| S5 | take profit: first close ≥ entry +20% → sell **all** next open |

## Judging (per variant, vs base)
- Trade level: paired difference in R per signal (variant − base), two-way clustered (stock, entry month) 95% interval.
- Portfolio: 10 slots / 1% risk and 30 slots / 0.33% risk, idle SPY, median of 10 random same-day orders; CAGR and max drawdown.
- **A rule is PROVEN (keep)** if switching it off lowers R with the interval below zero in development AND lowers R in validation.
- **A rule should be DROPPED** if switching it off raises R with the interval above zero in development AND raises R in
  validation, with portfolio CAGR not lower in both periods.
- **Otherwise: NO EVIDENCE** — the rule is unproven. Playbook §0 (fewer rules) → candidate to remove at the Jan 29 review
  only if it also doesn't cut drawdown.
- For S4/S5 (adding a rule): ADOPT only under the DROPPED-style test in reverse (R higher, dev interval above zero, val higher,
  portfolio CAGR not lower in both periods).
- Holm correction across the 5 variants on the development intervals.

## Holdings rule (H) — event study
S&P 500 members on the day (point-in-time list). Event = first close where close < 200-day and 50-day < 200-day after ≥ 20
sessions without it. Measure the stock's return minus SPY's over the next 63 / 126 / 252 sessions (from the next open).
**Cutting half is supported** if the 126-session excess return is negative with the clustered interval below zero in
development AND negative in validation. Otherwise: no evidence.

Live app unchanged (frozen to Jan 29, 2027). Results with no edge are reported.
