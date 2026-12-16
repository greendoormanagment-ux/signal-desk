# Earnings-gap system (SEC dates) vs SPY — results (run 2026-11-21)

Pre-registered in `earngap-preregistration.md`. Earnings dates from SEC 8-K Item 2.02 (`fetch_earn_dates.py`, run by Tony):
4,049 tickers matched, 3,241 with dates; **2,285 stocks** of the 5,671-stock universe have dates inside their price history
(137,084 dates). Dev 2005–16 · val 2017–25 · 2026 sealed. T5 entry rule, original stop, idle money in SPY.

## Verdict: ❌ FAIL — but the closest any system has come, and the earnings effect is real

| | Dev CAGR | Max DD | Val CAGR | Max DD | Bootstrap > 0 | Holm p | Val at 0.20% cost |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **SPY** | **7.5%** | −55.2% | **14.9%** | −33.7% | – | – | – |
| EG10 (10 slots, 1% risk) | 8.1% | −56.0% | 10.1% | −42.1% | 15% | 0.85 | 9.4% |
| EG30 (30 slots, 0.33% risk) | **10.1%** | −56.0% | **16.3%** | −36.0% | 70% | 0.60 | 15.8% |

**EG30 passes 4 of 5 items** — beats SPY in both periods (+2.6 / +1.4 pts a year), drawdown within 5 pts, survives the
stress cost, trade-level edge proven — and **fails item 2** (bootstrap 70% vs 80% required): the margin over SPY is
not large enough to rule out luck. EG10 fails items 1–4 (10 slots again too dependent on which signals fill them).

Trade level (both candidates, same trades): dev **+1.18R** [+0.50, +1.86], n 1,056 · val **+1.21R** [+0.38, +2.04], n 1,963 ·
16% winners, median −1.0R. Matches T5 (+1.2R).

## Two checks run after the verdict (they don't change it)

**1. Survivorship — the result is flattered.** Earnings dates exist only for companies still registered with the SEC
today (2,328 active, 4 delisted). The same price-only gap trades earned **+0.89R / +0.91R** (dev / val) on these
surviving companies but only **+0.19R / +0.27R** on the rest. Companies that later failed are missing from this test,
so EG30's +1–3 pts over SPY is very likely an overstatement.

**2. Earnings effect — real, beyond survivorship.** Among surviving companies only (same bias on both sides):

| Survivors only | Earnings-day gaps | Other gaps |
| --- | --- | --- |
| G1 dev | **+1.24R** [+0.55, +1.93] (n 1,020) | +0.24R [−0.34, +0.82] (n 561) |
| G1 val | **+1.23R** [+0.38, +2.07] (n 1,901) | +0.38R [−0.15, +0.91] (n 1,142) |
| G2 dev | **+1.29R** [+0.52, +2.06] (n 761) | +0.59R [−0.23, +1.42] (n 379) |
| G2 val | **+1.69R** [+0.51, +2.88] (n 1,312) | +0.23R [−0.28, +0.74] (n 675) |

Earnings-day gaps beat other gaps by about +0.7 to +1.5R in all four comparisons; only the earnings-day intervals
stay above zero. (The difference itself was not formally tested — intervals overlap in some rows.)

## What it means
- **Gaps on earnings day are the strongest signal found so far**, and the effect holds within the same set of stocks.
- **As a stand-alone system it is not proven to beat SPY**: statistically short, and survivorship flatters it.
- To measure it fairly, the test needs **earnings dates for companies that no longer exist** (EDGAR still holds their
  filings; the ticker → company match for dead companies is the hard part — `fetch_sec.py` has a name-matching method).
- Meanwhile it is a strong candidate as an **entry/ranking input** in the next-version package (with the original stop),
  and 30 smaller positions beat 10 larger ones again.

Rule register: "Earnings gap as its own entry setup" → 🟡 closest to passing (EG30 4/5; survivorship-flattered);
next: re-test with delisted companies' earnings dates. Live app unchanged (frozen to Jan 29, 2027).
