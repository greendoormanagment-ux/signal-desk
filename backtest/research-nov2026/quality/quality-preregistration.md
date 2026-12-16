# Quality / value tests (Buffett, Lynch, Graham) — pre-registration (locked 2026-11-22, before the data arrives)

Round 8 plan (Oct 24): test business-quality and value approaches, alone and combined with trend. Playbook §0 method.
**Development 2011–2016** (SEC machine-readable financials only cover most companies from ~2009–2011, and the tests need 1–2
years of history), **validation 2017–2025**, 2026 not used. EODHD all-US incl. delisted, restricted to stocks with SEC
financials (fetch_fundamentals.py). Point-in-time: a number is used only after its 10-K/10-Q **filing date**.

## Inputs (as of each rebalance day)
- Annual figures = latest fiscal-year (≈12-month) value from a 10-K filed by that day: net income, diluted EPS, revenue.
- Balance sheet = latest value from any 10-K/10-Q filed by that day: stockholders' equity, long-term debt (missing → 0), total liabilities.
- Shares = latest EntityCommonStockSharesOutstanding (fallback: diluted weighted shares). Price = that day's close.
- P/E = price ÷ diluted EPS (EPS > 0 only) · P/B = market cap ÷ equity (equity > 0 only) · ROE = net income ÷ equity ·
  Debt/Equity = long-term debt ÷ equity · EPS growth = this fiscal year's diluted EPS ÷ last year's − 1 (both > 0).

## Screens (eligible: price ≥ $5, 50-day dollar volume ≥ $20M)
| ID | Style | Must pass | Rank (best 20 bought) |
| --- | --- | --- | --- |
| BUF | Buffett quality at a fair price | ROE ≥ 15% · Debt/Equity ≤ 0.5 · 0 < P/E ≤ 25 | highest ROE |
| LYN | Lynch growth at a reasonable price | EPS growth ≥ 20% · PEG = P/E ÷ (growth %) ≤ 1 · P/E > 0 | lowest PEG |
| GRA | Graham cheap and safe | 0 < P/E ≤ 15 · P/B ≤ 1.5 · positive EPS in each of the last 3 fiscal years · Debt/Equity ≤ 0.5 | lowest P/E × P/B |
| BUF-T, LYN-T, GRA-T | same + **trend** | also close > 200-day average and 50-day > 200-day | same |

## Portfolio
Rebalance on the first trading day of each month (decided at the close, traded next open), top 20 equal weight (fewer if fewer
pass; the rest in SPY), 0.07% per side on the traded fraction (stress 0.20%). A stock that stops trading is valued at its last close.

## Pass bar (all must hold, vs SPY total return) — Holm over the 6 candidates
1. CAGR beats SPY in development 2011–16 **and** validation 2017–25.
2. Validation monthly block bootstrap ≥ 80% above zero and Holm-adjusted p < 0.05.
3. Max drawdown no worse than SPY's + 5 points, each period.
4. Still beats SPY in validation at 0.20% costs.
5. Ahead of SPY in ≥ 60% of rolling 3-year windows (2011–25).
Scorecard reported for each (gap to SPY, average holding return per month vs SPY, worst drop).
Live app unchanged (frozen to Jan 29, 2027).
