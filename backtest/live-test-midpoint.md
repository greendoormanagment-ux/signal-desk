# Live test — mid-point check (Nov 2 → Dec 1, 2026)

Rules measured: v2.16 until 11/11, v2.16.3 after (amendment 11/11). Source: Decision Log (Scans + Trades), read 12/2. R only — no account values in this public file.

## 1. Compliance scorecard (execution-discipline test)

| Item | Count | Notes |
| --- | --- | --- |
| Market gate reading | CORRECTION on every logged day (25 of 25) | SPY 1–9% and QQQ 4–14% below their falling 50-day lines; 6–10 distribution days |
| Entry scans logged | 838 (81 stocks) | 556 DON'T BUY · 282 SELL · **0 BUY** · 7 breakout setups, all blocked by the gate |
| Valid signals taken | 0 of 0 | no BUY was possible in CORRECTION |
| Missed signals | 0 | |
| Unauthorized entries | **0** | no new trades since 10/28 |
| Stop violations | **0** | LLY stop hits honored in both accounts (Kids 11/19 at the stop; Fidelity 11/20, next session, above the stop) |
| Sizing violations | 0 | no entries |
| Manual overrides ("My Call") | 0 | |
| Position Reviews logged | 70 | HOLD 48 · SCALE_OUT 15 · SELL_ALL 6 · TIGHTEN_STOP 1 |

**Execution issue found (not a rule break):** the Fidelity stop was a *stop-limit*; LLY fell through the limit and the order didn't fill. Sold at the next session. Fix in place: use stop-market (stop loss) orders, and check that fractional shares are covered.

**Verdict: 100% rule-following so far.** The test has had no buy signals to follow, so it has measured holding and selling only. If the gate stays in CORRECTION, the January review will have few or no entries to judge — that is the rules working, not a failure.

## 2. Original stop vs actual exit (trades closed since 10/29)

| Trade | Actual (A2 trail + rules then in force) | Original stop only (shadow) | Difference |
| --- | --- | --- | --- |
| MRVL (real) 10/29 | −1.23R | −1.23R (gapped through both stops) | 0 |
| AMZN (real) 10/30 | −1.34R | −1.34R (gapped through both stops) | 0 |
| LLY T4k (real) | +2.33R (half 11/09 +2.58R · rest 11/20 +2.11R) | +2.26R, still open (12/1 close) | +0.07R |
| LLY Kids (real) | +2.05R (half 11/09 +2.41R · rest 11/19 +1.70R) | +2.05R, still open (12/1 close) | 0 |
| BP (paper) 11/03 | +0.78R (trim before earnings) | about −0.57R, still open (11/20 price) | +1.35R |
| XOM (paper) 11/04–06 | +0.34R (trims before earnings) | about −0.19R, still open (11/30 price) | +0.53R |
| **Real total** | **+1.81R** | **+1.74R** | **+0.07R** |
| **Paper total** | **+1.12R** | **about −0.76R** | **+1.88R** |

Shadow positions are still open, so the shadow column isn't final. **Six trades decide nothing**: the backtests (20,000+ trades) found the original stop better and the pre-earnings trims harmful on average; this month the trims happened to help (BP, XOM). Keep tracking; the switch decision is Jan 29.

## 3. Three-number scorecard
- **Live test:** no new trades since 11/2 — not measurable yet.
- **Best researched version** (breakouts + earnings gaps, original stop + Stage 4, current gate, 20 positions, idle SPY; `research-nov2026/`): gap to SPY **−0.2 / −1.4 pts a year** (2005–16 / 2017–25) · average **+0.92R / +0.67R** per trade · worst drop **−57.0% / −34.6%** (SPY −55.2% / −33.7%). A tie with SPY, not a win.

## 4. Nightly scanner plan
Planned for the next version as a "breakouts only" shortlist. **Recommendation: hold it until Jan 29.** The Nov 21–23 tests found breakouts are the weakest part of the system (5.7–9.9% a year alone in 2017–25 vs SPY 14.9%). Building a breakout scanner now would automate the weak link. Decide what the scanner looks for after the next-version decision (and after the SPY trend-following test).

## 5. Next-version list
Kept in **`OPEN-ITEMS.md`** (repo root) so it lives in one place.
