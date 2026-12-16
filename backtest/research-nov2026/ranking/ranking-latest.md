# Signal ranking test — results (run 2026-11-21)

Pre-registered in `backtest/ranking-preregistration.md` (locked 2026-11-11). Breakouts only, **original stop**, live gate,
all US incl. delisted (5,671 stocks), 10 slots, 1% risk, idle SPY, Round 8 costs. 15,586 signals (dev 7,835 · val 7,751).
Models fitted on 2005–16 only and frozen before validation: `rank_frozen.json`, SHA-256
`d57fd262d885070af652ea649dadca48b81d6100e3902e43260001d49e2fc979` (saved to OneDrive before the validation run; GitHub commit
not possible this session — read-only access). Validation 2017–25 run once. 2,000 random same-day orders as the control.

## Verdict: ❌ no ranking passes — M1 (simple composite) comes close (3 of 5)

| Validation 2017–25 | CAGR | vs SPY | Max DD | 2017–21 | 2022–25 | Beats random | Mean R of trades taken | Top-5% winners caught |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SPY | 14.9% | – | −33.7% | | | | | |
| **M0 current score** | 7.5% | −7.4 | −39.9% | 13.0% | 1.8% | 46% | +0.47R | 11 / 387 |
| **M1 simple composite** | **11.8%** | −3.2 | **−30.5%** | 15.6% | 8.0% | **93.6%** | +0.79R | 13 / 387 |
| M2 big-winner model | 6.0% | −8.9 | −38.3% | 11.5% | 0.1% | 21% | +0.26R | 7 / 387 |
| M1 without footprints | 10.8% | −4.2 | −30.2% | 14.9% | 6.7% | 87.5% | +0.58R | 11 / 387 |
| M2 without footprints | 5.7% | −9.2 | −36.7% | 10.6% | 0.7% | 18% | +0.34R | 8 / 387 |

Random orderings: 5th / 50th / 95th percentile CAGR = 4.1% / 7.7% / 12.2%.

**M1 checks:** ✅ +4.3 pts a year over M0 (needs +2.0) · ❌ beats 93.6% of random orders (needs 95%) · ✅ drawdown 9 pts
*better* than M0 · ✅ beats M0 in both halves · ❌ trades taken average +0.32R more than M0's, but the 95% interval
(−0.39 to +1.03) includes zero. → **FAIL** (all five required). In development (2005–16) M1 did *not* beat M0
(6.6% vs 7.2%), so its validation lead is not confirmed by the earlier years either.

## What it means
- **The current score (M0) is no better than random** (46th percentile of 2,000 random orders) — confirms the day-30 finding.
- **M1's directions say: prefer bigger, calmer, less-stretched breakouts** — S&P members, more dollar volume, lower ATR,
  less far above the 50- and 200-day, but closer to the top of the 5% pivot window; avoid stocks that already ran
  (3-month strength vs SPY scored negative). Opposite of "buy the strongest, most extended stock".
- Promising (lower drawdown, +4 pts a year in 2017–25) but not proven; it did not show up in 2005–16.
- The bigger problem is the base: **breakouts + original stop in 10 slots made 7.5% a year vs SPY's 14.9%** in 2017–25.
  Ranking helps around the edges; it does not close that gap.

## Next
Per the pre-registration, nothing is promoted. M1 stays a hypothesis to judge on new data (2026 onward / the live test);
the portfolio-capacity test (10 vs 15 vs 20 slots, Nov 30) is the next lever — the earnings-gap test showed 30 small
positions beat 10 large ones. Live app unchanged (frozen to Jan 29, 2027).
