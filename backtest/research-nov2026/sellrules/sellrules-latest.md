# Sell rules tested alone — results (run 2026-11-22)

Pre-registered in `sellrules-preregistration.md` (saved to OneDrive before the run). Breakouts, live gate, original stop,
EODHD all-US incl. delisted. 15,586 base signals (dev 7,835 · val 7,751). Paired trade-by-trade differences, two-way
clustered intervals, Holm over 5 variants. Portfolios: median of 10 random same-day orders, idle SPY.
SPY: 7.5% a year (2005–16) · 14.9% (2017–25).

## Results

| Variant | Mean R dev / val | ΔR vs base dev [95%] | ΔR vs base val | 10-slot CAGR dev / val | 30-slot CAGR dev / val | Verdict |
| --- | --- | --- | --- | --- | --- | --- |
| **BASE** (all rules on) | 0.90 / 0.57 | – | – | 6.9% / 9.5% | 6.8% / 9.9% | – |
| S1 7.5% loss rule OFF | 0.91 / 0.58 | +0.006 [0.000, +0.013] | +0.006 | 6.6% / 9.6% | 6.6% / 10.6% | **No evidence** — the rule almost never matters |
| S2 Stage 4 exit OFF | 6.61 / 1.00 | +5.77 [+4.47, +7.06] | +0.17 (n.s.) | **0.3% / 4.6%** | **3.5% / 6.6%** | **No evidence per trade — but the portfolio collapses without it** |
| S3 both OFF | 6.72 / 1.03 | +5.87 | +0.18 (n.s.) | 0.9% / 3.1% | 4.3% / 6.3% | as S2 |
| S4 sell half at +20% | 0.62 / 0.39 | **−0.28 [−0.37, −0.19]** | **−0.18** | 6.1% / 8.0% | 5.8% / 8.0% | ❌ **Hurts — don't adopt** |
| S5 sell all at +20% | 0.26 / 0.19 | **−0.56 [−0.75, −0.38]** | **−0.36** | 5.3% / 7.5% | 6.9% / 8.1% | ❌ **Hurts — don't adopt** |

### Holdings rule (S&P 500 members entering Stage 4; stock minus SPY, from the next open)
| | 3 months | 6 months | 12 months | Share that beat SPY (6 mo) |
| --- | --- | --- | --- | --- |
| 2005–16 (n ≈ 3,570) | +0.2% | +0.7% [−0.2, +1.7] | +1.0% | 51% |
| 2017–25 (n ≈ 3,130) | −0.5% | **−1.8% [−2.8, −0.7]** | −2.3% | 43% |
Verdict: **No evidence** (pre-registered test needs a lag in both periods; 2005–16 shows none).

## What it means
1. **Taking profit at +20% costs money — clearly.** Selling half lowers the average trade by about 0.2–0.3R; selling all by
   about 0.4–0.6R, in both periods, and portfolios do worse. The big winners pay for everything, and this rule cuts them.
   → Remove the "+20% optional" sell prompt in the next version (or show it as "data says hold").
2. **The 7.5% loss rule is redundant.** With the original stop already ~7–8% below the entry, it changes almost nothing
   (+0.006R). → Candidate to remove at the Jan 29 review (fewer rules, same results).
3. **The Stage 4 exit is essential at the portfolio level.** Per trade, switching it off looks better (a few positions ride for
   years), but the account does much worse: 10-slot CAGR falls from 6.9% → 0.3% (dev) and 9.5% → 4.6% (val), because
   slots stay tied up in dead positions. Not "proven" by the trade-level test, but the portfolio evidence says keep it.
4. **Holdings Stage 4 → cut half: unproven.** Stocks entering Stage 4 did *not* lag SPY in 2005–16; they lagged by about
   1.8% over six months in 2017–25. Mixed — keep it as a caution, not a rule.

Rule register: 7.5% loss rule → ⚪ no evidence (redundant) · Stage 4 exit → 🟡 keep (portfolio evidence) ·
Take profit +20% → ❌ hurts (both versions) · Holdings Stage 4 cut half → ⚪ no evidence.
Live app unchanged (frozen to Jan 29, 2027).
