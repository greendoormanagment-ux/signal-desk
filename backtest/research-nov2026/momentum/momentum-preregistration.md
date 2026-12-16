# Pure momentum ranking — pre-registration (locked 2026-11-21, before the run)

Rule register item: "Pure momentum ranking (strongest stocks, rebalanced monthly)" — due Nov 30.
Follows Playbook §0: rules fixed before the run, built on 2005–16, checked on 2017–25, **2026 stays sealed**.

## Why this test exists
Earlier momentum runs (Round 1–3) used free data, S&P 500 only, 2017–26. Gate 2 (Round 3) found momentum
**behind SPY on 2017–25** once execution was realistic. Those years are therefore already "seen". This run adds
what was missing: 2005–16 (incl. the 2008 crash and the 2009 momentum crash), and the all-US universe
**including delisted stocks** (EODHD, cleaned with `data_clean.py` via `prep_universe.py`).

## Data
- EODHD all-US daily bars 2003–2026 (10,502 files, active + delisted), split/dividend-adjusted; SPY from the same source.
- Kept: stocks ever ≥ $5 with ≥ $20M/day 50-day average dollar volume, 300+ bars, repaired by `data_clean.py`.
- S&P 500 point-in-time membership: `sp500_ticker_start_end.csv`.

## The rule (fixed — no tuning)
On the first trading day of each month, at the close: rank eligible stocks by **12-1 month return**
(close 21 sessions ago ÷ close 252 sessions ago − 1). Eligible = close ≥ $5, 50-day avg dollar volume ≥ $20M,
close above its 200-day average. Buy the **top N, equal weight, at the next day's open**; hold until the next
rebalance. Cost **0.07% per side** on the traded fraction (stress check at 0.20%). Engine: `systems.momentum_open`.

## Candidates (4, judged together — Holm correction on the bootstrap)
| ID | Candidate |
| --- | --- |
| M1 | All-US, top 10 |
| M2 | S&P 500 members on the rebalance day only, top 10 |
| M3 | All-US, top 20 |
| M4 | Core + satellite: 80% SPY + 20% M1, rebalanced back to 80/20 monthly |

## Pass bar (all must hold, after costs, vs SPY with dividends)
1. Beats SPY's CAGR in **development 2005–16** and in **validation 2017–25**.
2. Validation monthly block bootstrap (6-month blocks): share of resamples above zero ≥ 80%, and the
   Holm-adjusted one-sided p-value (= 1 − share) < 0.05 across the 4 candidates.
3. Max drawdown no worse than SPY's + 5 points (each period).
4. Still beats SPY in validation at the 0.20% stress cost.
5. Ahead of SPY in ≥ 60% of rolling 3-year windows (2005–25).

A candidate that fails any item fails. Results with no edge are reported, not dropped. Nothing changes in the
live app (frozen until Jan 29, 2027).

## Known limits (stated in advance)
- The $20M dollar-volume floor is fixed in nominal dollars, so early years have a slightly smaller universe.
- Delisting returns: a stock that stops trading is valued at its last close (no −100% for bankruptcies that
  delist before the final print) — this flatters returns a little.
- Prices are dividend-adjusted, so SPY and the stocks are both compared on total return.
