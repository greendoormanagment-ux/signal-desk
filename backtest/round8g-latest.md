# Half size in PRESSURE — does it beat UPTREND-only? (2027-01-02, test 21)

Pre-registered in `backtest/pressure-half-size-preregistration.md` (locked before the run). Code: `scripts/backtest/run_round8g.py`, committed before the run. Breakouts only, all US stocks (5,671, delisted included), costs as in Round 8, 10 slots, idle money in SPY, portfolio = median of 10 random same-day orders. The gate read PRESSURE on 53.5% of days in 2005–16 and 50.3% in 2017–25.

## Verdict: 🟡 INCONCLUSIVE → the live rule stays (real money in UPTREND only)

| Stop | Period | G1: UPTREND only (live rule) | G2: + half size in PRESSURE | G2 − G1 return |
| --- | --- | --- | --- | --- |
| A2 trail (live) | 2005–16 | 3.9%/yr · DD −50.3% | 4.1%/yr · DD −59.7% | +0.2 pts |
| A2 trail (live) | 2017–25 | 4.9%/yr · DD −38.1% | 5.3%/yr · DD −34.8% | +0.5 pts |
| Original stop | 2005–16 | 7.6%/yr · DD −68.7% | 7.5%/yr · DD −57.3% | −0.1 pts |
| Original stop | 2017–25 | 13.7%/yr · DD −35.9% | 10.0%/yr · DD −37.0% | **−3.7 pts** |

| Locked condition for ADOPT | A2 trail | Original stop |
| --- | --- | --- |
| 1. At least +1.0 pt/yr in both periods | ❌ | ❌ |
| 2. Drawdown no more than 2 pts deeper in both periods | ❌ (9.4 pts deeper in 2005–16) | ✅ |
| 3. PRESSURE trades positive (development interval above 0) | ❌ | ✅ |
| **Verdict for this stop** | INCONCLUSIVE | **KEEP G1** (G1 equal or higher in both periods) |

The locked rule needs both stops to agree. They don't, so the overall verdict is INCONCLUSIVE and the more cautious rule stays.

## Other measures

| Stop | Period | Variant | vs SPY (pts/yr) | Sharpe | Calmar | CAGR range over the 10 orders |
| --- | --- | --- | --- | --- | --- | --- |
| A2 trail | 2005–16 | G1 / G2 | −3.6 / −3.4 | 0.31 / 0.29 | 0.08 / 0.07 | 1.9 to 8.0 / 2.8 to 6.7 |
| A2 trail | 2017–25 | G1 / G2 | −10.1 / −9.6 | 0.34 / 0.36 | 0.13 / 0.16 | 3.1 to 7.4 / 2.6 to 7.2 |
| Original | 2005–16 | G1 / G2 | +0.1 / −0.1 | 0.42 / 0.45 | 0.11 / 0.13 | 4.4 to 10.6 / 5.1 to 9.7 |
| Original | 2017–25 | G1 / G2 | −1.3 / −4.9 | 0.70 / 0.56 | 0.41 / 0.29 | 7.7 to 16.0 / 6.6 to 17.3 |

**Trade level (mean R, 95% interval clustered by stock × entry month):**

| Stop | Period | PRESSURE entries | UPTREND entries |
| --- | --- | --- | --- |
| A2 trail | 2005–16 | +0.07 [−0.02, +0.16], n 7,797 | +0.24 [+0.12, +0.36], n 5,169 |
| A2 trail | 2017–25 | +0.05 [−0.03, +0.14], n 6,718 | +0.11 [−0.04, +0.25], n 5,574 |
| Original | 2005–16 | +0.72 [+0.46, +0.98], n 4,643 | +1.15 [+0.74, +1.57], n 3,192 |
| Original | 2017–25 | +0.44 [+0.22, +0.67], n 4,186 | +0.72 [+0.34, +1.09], n 3,565 |

**Slots (median order).** UPTREND breakouts skipped because all 10 slots were full, and how many of those were skipped while a PRESSURE position held a slot:

| Stop | Period | G1: skipped (days) | G2: skipped (days) | G2: with a PRESSURE position in a slot |
| --- | --- | --- | --- | --- |
| A2 trail | 2005–16 | 1,429 (157) | 4,980 (763) | 4,978 |
| A2 trail | 2017–25 | 2,688 (275) | 5,084 (700) | 5,043 |
| Original | 2005–16 | 858 (126) | 2,924 (672) | 2,924 |
| Original | 2017–25 | 974 (146) | 3,380 (697) | 3,380 |

**Regimes: portfolio return on the days in each regime, annualized, G1 / G2.** Regimes as in Round 8a; high volatility overlaps the other three. Bear, sideways and high-volatility figures come from few days, so read them as rough.

| Stop | Period | Bull | Bear | Sideways | High volatility |
| --- | --- | --- | --- | --- | --- |
| A2 trail | 2005–16 | 15.8 / 17.7 | −14.4 / −19.4 | −32.3 / −35.1 | −8.9 / −19.6 |
| A2 trail | 2017–25 | 13.4 / 13.1 | 27.6 / 31.4 | −64.1 / −62.6 | 16.6 / 27.5 |
| Original | 2005–16 | 20.7 / 20.3 | −21.6 / −18.5 | −23.5 / −25.7 | −12.8 / −10.8 |
| Original | 2017–25 | 21.5 / 21.3 | 38.9 / 25.9 | −57.5 / −63.9 | 43.9 / 31.6 |

## What it means
- **Halving the size does not fix the slot problem.** A half-size trade still takes a whole slot. In G2 roughly 70–75% of all buys were PRESSURE buys, and UPTREND buys fell by more than half.
- **PRESSURE trades are weaker than UPTREND trades in all four comparisons.** With the live stop their average is not clearly above zero.
- **With the original stop (the leading candidate for Jan 29) it did not help:** flat in 2005–16 and 3.7 points a year worse in 2017–25.
- **The gaps under the live stop (+0.2 and +0.5 points) are much smaller than the spread between random orders,** so they are not evidence of a gain.

## Checks and limits
- **Matches round 8e.** The G1 results land within 0.2 pts/yr of the published ones (3.9 / 5.0 / 7.6 / 13.8) on the same 5,671 stocks.
- **2026 sealed.** Prices were cut at 2025-12-31 before signals and trades were computed; trades still open then are valued at the last 2025 close. The one exception is the Round 8 file repair, which still saw the whole price file. Round 8e did not cut, which probably explains why its PRESSURE average for 2017–25 was higher (+0.57R vs +0.44R here).
- Price rules only (no EPS or earnings-date rules), rules-based market reading, and results depend on the 10-slot construction. Half size with its own separate slots was not tested.

_Generated by scripts/backtest/run_round8g.py from privately held EODHD data (raw data not in this repo)._
