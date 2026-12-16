# Market gate variants + "missing the bottom" — pre-registration (locked 2026-11-22, before any run)

Rule register (Nov 30): market gate definition never varied; Tony's question: does the gate make him miss the rebound after a
bottom? Playbook §0: development 2005–16, validation 2017–25. 2026 not used. EODHD all-US incl. delisted, Round 8 costs.

## Part A — gate variants on the next-version package
System held fixed: breakouts + earnings-day gaps, original stop + Stage 4 exit, no 7.5% rule, no profit taking, 20 positions,
0.5% risk, max 10%, idle money in SPY, earnings gaps first. Only the gate that blocks NEW buys changes:
| ID | Gate (new buys blocked when…) |
| --- | --- |
| G0 | **current**: live gate says CORRECTION (SPY and QQQ both below a falling 50-day) |
| G1 | live gate says CORRECTION **or PRESSURE** (stricter — the v2.16 real-money policy) |
| G2 | never (no gate) |
| G3 | SPY below its 200-day average (slow) |
| G4 | SPY below its 21-day average (fast — reopens soon after a bottom) |
Order luck is large (±3 pts), so each variant uses the median of **50** random same-day orders.
**Adopt a variant over G0** only if: CAGR higher than G0 in both periods; max drawdown no more than 3 pts worse than G0 in both
periods; and the validation monthly block bootstrap of (variant − G0) is ≥ 80% above zero with Holm p < 0.05 (4 variants).
Also reported: the 3-number scorecard, and for each SPY correction of 10%+ how many days after the SPY low each gate let
buying resume and how much SPY had already risen by then.

## Part B — "bottom leaders" (event study)
Episodes: every SPY decline of 10%+ from its prior 52-week high, 2005–25. Event day (knowable in real time): the first close
after the decline where SPY closes back above its 50-day average. Eligible stocks on the event day: price ≥ $5, ≥ $20M/day,
within 15% of their own 52-week high. **Leaders** = the 20 eligible stocks with the best return relative to SPY from SPY's peak
to the event day. Buy equal weight at the next open; measure return minus SPY over 63 and 126 sessions. Comparison groups:
all eligible stocks (equal weight), and the 20 worst relative performers among all liquid stocks (laggards).
**Supported** if leaders beat SPY over 126 sessions on average in both periods AND in at least 2/3 of all episodes.
Few episodes → low power; results are reported per episode.

Live app unchanged (frozen to Jan 29, 2027).
