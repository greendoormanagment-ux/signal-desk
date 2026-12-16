# Quality / value tests (Buffett, Lynch, Graham) + ingredients/combination — results (run 2026-11-22)

Pre-registered in `quality-preregistration.md` and `qcombo-preregistration.md` (both saved before the data arrived).
SEC companyfacts via `fetch_fundamentals.py` (run by Tony): 5,188 stocks with financials; 4,208 also in the price data
(incl. delisted). Development 2011–16 (SPY 12.2% a year) · validation 2017–25 (SPY 14.9%). 2026 not used.

## ⚠ Bug found and fixed during the run (look-ahead through stock splits)
EODHD prices are adjusted for later splits; SEC EPS and share counts are as reported. So in the first run a stock that split
later looked several times cheaper than it really was — and stocks that later split are mostly winners. That inflated the value
screens (Graham 2017–25: 23.3% a year in the first run). Fix: splits detected from SEC EPS restatements and confirmed by a
matching jump in shares outstanding (387 stocks; e.g. AAPL 7:1 2014 and 4:1 2020, NVDA, TSLA, GOOGL, AMZN, GE 1:8, C 1:10);
each day's price is multiplied back by the splits that came after it. All results below are after the fix.
**Still not corrected (so the value numbers below remain somewhat flattering):** splits that couldn't be confirmed (~800 stocks),
and dividend adjustment (past prices are lowered by later dividends, making high-dividend stocks look cheaper).

## Part 1 — whole styles. Verdict: ❌ none passes

| | 2011–16 CAGR | Max DD | 2017–25 CAGR | Max DD | Bootstrap > 0 | Avg names passing |
| --- | --- | --- | --- | --- | --- | --- |
| **SPY** | **12.2%** | | **14.9%** | −33.7% | | |
| Buffett (BUF) | 11.1% | −28.8% | 14.4% | −40.5% | 42% | 158 |
| Lynch (LYN) | 10.0% | −38.6% | 9.5% | −49.4% | 15% | 276 |
| Graham (GRA) | 17.4% | −35.3% | 14.7% | −54.9% | 56% | 82 |
| **Buffett + trend (BUF-T)** | **13.8%** | −19.9% | **16.1%** | −37.3% | 59% | 81 |
| Lynch + trend (LYN-T) | 10.0% | −26.9% | 13.7% | −38.4% | 37% | 148 |
| Graham + trend (GRA-T) | 17.1% | −20.4% | 13.8% | −47.4% | 52% | 38 |
(first, uncorrected run for reference: GRA 19.3% / 23.3%, GRA-T 18.5% / 18.4%)

- **Buffett + trend is the best result:** beats SPY in both periods (+1.6 / +1.2 pts a year) with a drawdown within limits — but
  the lead is far too small to rule out luck (59%; 80% needed), and it fails the stress-cost check.
- **Graham** beat SPY in 2011–16 but matched it in 2017–25 with much deeper drops (−55%), and its numbers are still the most
  exposed to the remaining dividend bias.
- **Lynch** (growth at a reasonable price) trailed SPY in both periods.
- **Adding trend helped every style's drawdown** (often by 10+ points) — the market-trend idea keeps showing up as useful.

## Part 2 — ingredients one at a time (2011–16 only). Verdict: none kept → no combination built
| Ingredient | Avg monthly spread (best fifth − worst fifth) | t | Positive years |
| --- | --- | --- | --- |
| Low P/E | +0.43% | 1.62 | 5 / 6 |
| Low P/B | +0.24% | 0.92 | 3 / 6 |
| Trend | +0.08% | 0.24 | 3 / 6 |
| PEG | +0.03% | 0.12 | 2 / 6 |
| Earnings consistency | +0.02% | 0.09 | 3 / 6 |
| ROE | +0.01% | 0.06 | 3 / 6 |
| Low debt | −0.04% | −0.21 | 2 / 6 |
| EPS growth | −0.17% | −1.17 | 2 / 6 |
Rule: keep if spread > 0 with t ≥ 2.0 and positive in ≥ 4 of 6 years. **Low P/E came closest** (5 of 6 years) but missed
t ≥ 2. By the pre-registered rule, no combination is built — mixing ingredients that don't work alone can't be trusted to work.

## What it means
- With honest prices, **no investor's recipe and no single ingredient beat SPY reliably** in 2011–25.
- The best candidates: **Buffett + trend** (small lead, not proven) and **low P/E** (most consistent ingredient, not proven).
- Same lesson as the technical tests: **trend/market filters improve the ride** (smaller drops); picking still doesn't beat SPY.
- Data note: the split fix took 23% → 15% for Graham — a reminder to distrust any backtest that looks too good.
Live app unchanged (frozen to Jan 29, 2027).
