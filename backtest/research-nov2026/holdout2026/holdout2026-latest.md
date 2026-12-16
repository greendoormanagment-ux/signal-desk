# 2026 holdout check — results (run 2026-11-22)

Pre-registered in `holdout2026-preregistration.md` (SHA-256 11d3f8c9…8a94, saved to OneDrive before the run).
Earnings gaps only, 20 positions, 2026-01-02 → 2026-10-23 (204 sessions). First and only use of the 2026 data for this rule.

## Verdict: ❌ FAIL — the edge did not show up in fresh data

| 2026 (Jan 2 – Oct 23) | Total return | Max drawdown | At 0.20% costs | Range across same-day orders |
| --- | --- | --- | --- | --- |
| **SPY** | **+12.1%** | −8.9% | – | – |
| **EG20 (the test)** | **+10.4%** | **−22.8%** | +9.0% | +4.6% to +20.9% |
| EG10 (context) | +26.3% | −29.6% | +25.4% | +5.9% to +39.3% |
| EG30 (context) | +4.9% | −23.3% | +3.7% | −2.2% to +10.8% |

Both pass items fail: return below SPY (+10.4% vs +12.1%), and drawdown far worse (−22.8% vs SPY's −8.9%; limit −13.9%).

Trades: 346 earnings-gap signals in 2026; 299 closed (270 stopped, 20 gapped through the stop, 9 Stage 4 exits), 47 still
open on Oct 23. Closed trades averaged −1.05R — biased low because the winners are mostly still open, but the portfolio
total (open positions marked to market) is the fair number, and it trailed SPY with more than twice the drawdown.

EG10's +26% is context only and not a result: it depends on which ~36 trades filled the 10 slots (range +6% to +39%).
Picking it now would be the same after-the-fact choice this check exists to prevent.

## What it means
- Earnings gaps had a real per-trade edge across 2005–25, but as a portfolio they did not beat SPY in unseen 2026 data, and
  they were much bumpier.
- They stay a **hypothesis**, not the core of the next version. They can still be logged and tracked live (info only).
- 2026 is now used. Future confirmation has to come from live, forward data (the live test from Jan 2027).
- Summary of the last two days: nothing tested beats SPY reliably. The strongest, consistently supported findings are about
  **exits and sizing** (original stop, Stage 4 exit, no profit-taking at +20%, more positions), not about picking.
