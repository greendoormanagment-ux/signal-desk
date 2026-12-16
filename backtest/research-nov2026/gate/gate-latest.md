# Market gate variants + "missing the bottom" — results (run 2026-11-22)

Pre-registered in `gate-preregistration.md` (saved to OneDrive before the run). Package system (breakouts + earnings gaps,
original stop + Stage 4, 20 positions, idle SPY); only the gate that blocks new buys changes. Median of 50 random orders.

## Part A — which gate? Verdict: ✅ keep the current gate (G0). No variant beats it.

| Gate | 2005–16 CAGR | Max DD | 2017–25 CAGR | Max DD | Avg R dev / val | Middle 80% of orders (val) |
| --- | --- | --- | --- | --- | --- | --- |
| SPY | 7.5% | −55.2% | 14.9% | −33.7% | | |
| **G0 current** (no buys in CORRECTION) | **7.3%** | −57.0% | **13.5%** | −34.6% | 0.92 / 0.67 | 8.1–17.5% |
| G1 stricter (no buys in PRESSURE either) | 6.9% | −65.2% | 13.4% | −35.0% | 0.95 / 0.68 | 10.9–16.8% |
| G2 no gate | 3.1% | −65.4% | 8.9% | −40.8% | 0.91 / 0.68 | 6.1–12.9% |
| G3 SPY 200-day (slow) | 6.2% | −55.7% | 9.9% | −34.9% | 1.00 / 0.66 | 7.1–14.3% |
| G4 SPY 21-day (fast) | 2.9% | −58.4% | 8.1% | −36.4% | 0.90 / 0.63 | 5.8–12.0% |

Bootstrap vs G0 (validation): 9–40% above zero; Holm p = 1.0 for all. None adopted.
- **The gate matters a lot:** with no gate, returns fall by 4–5 pts a year and drawdowns deepen. It earns its place.
- **Faster is worse:** the 21-day gate reopens sooner but gets whipsawed by false starts (−4 to −5 pts a year vs G0).
- **Slower is worse:** the 200-day gate misses too much of each recovery.
- **Stricter (G1) ≈ G0:** blocking PRESSURE too gives about the same return with a deeper 2005–16 drawdown — no gain.

### How long after a market low each gate let buying resume (12 lows of 10%+, incl. the 2009 and Oct-2022 add-ons)
| Gate | Median days after the low | Median SPY rise already | Worst case |
| --- | --- | --- | --- |
| G4 fast | 6 | +6% | +19% |
| **G0 current** | **9** | **+7%** | +27% (2020) |
| G1 stricter | 16 | +9% | +29% |
| G3 200-day | 25 | +13% | +37% (2009) |
The current gate typically resumes buying ~2 weeks after the low, after SPY is up ~7%. **But the account doesn't miss that rise:
idle money sits in SPY, so it rides the rebound anyway.** The real cost of waiting only applies if idle money is in cash.

## Part B — buy the "bottom leaders" after a correction? Verdict: ❌ not supported — the opposite happened at big bottoms

| Pre-registered episodes | Leaders vs SPY, next 6 mo | Laggards vs SPY | Leaders beat SPY |
| --- | --- | --- | --- |
| 2005–16 (5) | −1.0% | +1.8% | 3 of 5 |
| 2017–25 (5) | +3.0% | +23.8% | 4 of 5 |
| **Add-on: the two biggest bottoms** (not in the pre-registered list — see below) | | | |
| Mar 2009 (−55%) | **−18.7%** | **+104.1%** | no |
| Oct 2022 (−25%) | **−18.8%** | +4.3% | no |
After the deepest bottoms, the stocks that held up best **lagged SPY by ~19% over six months**, while the most beaten-down
stocks rebounded hardest (2009: +104% vs SPY; 2020: +60%; 2025: +89%). "Stocks that stay green become the next leaders" did not
hold in this data — at real bottoms, leadership rotates to the hardest-hit names.

*Episode note:* the run's episode finder waited for SPY to near a new high before counting another decline, so it caught the
first bounces of 2008 and 2022 but missed the final lows (Mar 2009, Oct 2022). Those two were added afterwards with identical
measurements and are shown separately; they do not change any verdict (both make Part B weaker).

## What it means
1. **Keep the current gate.** It's the best of five, and the gate itself is worth ~4–5 pts a year.
2. **"Missing the bottom" is handled by idle money in SPY**, not by a faster gate. In your real accounts, keep uninvested money
   in SPY (or an S&P fund) rather than cash during corrections — that's the practical fix.
3. **Don't buy "the stocks that held up best" after a crash** — the data says they lag. A rebound strategy that buys beaten-down
   stocks is a different, untested idea (high risk: many beaten-down stocks are beaten down for good reasons).
Live app unchanged (frozen to Jan 29, 2027).
