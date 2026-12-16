# Gap-up system (price-only) vs SPY — pre-registration (locked 2026-11-21, before the run)

Rule register item: "Earnings gap as its own entry setup" — Round 8f T5 (11/16) found **+1.2R per trade with the
original stop** (SEC earnings dates, ~2,800 still-registered stocks) but never tested it as a stand-alone system
against SPY. This test does that. Playbook §0: rules fixed now, development 2005–16, validation 2017–25, **2026 sealed**.

## Data and the one deliberate change from T5
- EODHD all-US, 5,671 stocks after cleaning, **delisted included** (same pickle as the momentum test).
- **No earnings dates** (SEC fetch not available this session). So the gap rule fires on **any** qualifying gap,
  not only earnings days. Some gaps will be news, deals or upgrades instead of earnings. This is a different and
  broader test than T5; if it fails, the SEC-dated version is still open.

## Entry (T5 rule, minus the earnings-date condition) — signal at the close, buy the next open
Open ≥ 4% above the prior close · volume ≥ 2× the 50-day average · close in the upper half of the day's range ·
close above the 50-day and 200-day · app market gate not CORRECTION/UNKNOWN · price ≥ $5 · 50-day dollar volume ≥ $20M.
Stop = max(gap-day low, close × 0.92). **Exit = original stop** (`stop="fixed"`, engine `simulate_trades`, as in T5).

## Candidates (2, Holm-corrected)
| ID | Candidate |
| --- | --- |
| G1 | the rule above |
| G2 | G1 + stronger day: close ≥ 5% above the prior close and volume ≥ 3× (Round 1's earnings-gap thresholds) |

## Portfolio (Round 8 settings)
10 positions max, 1% risk per trade, max 20% per position, **idle money in SPY**. Costs 0.07%/side plus the Round 8
liquidity slippage. Same-day order: median of 10 random orders.

## Pass bar (all must hold, vs SPY total return)
1. Portfolio CAGR beats SPY in development **and** validation.
2. Validation monthly block bootstrap: ≥ 80% of resamples above zero and Holm-adjusted p < 0.05 (2 candidates).
3. Max drawdown no worse than SPY's + 5 points, each period.
4. Still beats SPY in validation with costs raised to 0.20%/side.
5. Trade level: ≥ 300 trades per period; development mean R > 0 with a 95% clustered interval above 0; validation mean R > 0.

Fail any item = fail. Results with no edge are reported. The live app does not change (frozen to Jan 29, 2027).
