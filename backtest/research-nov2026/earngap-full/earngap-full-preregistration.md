# Earnings-gap re-test with delisted companies — pre-registration (locked 2026-11-21, before the dates arrive)

Purpose: remove the survivorship bias found in `earngap-latest.md` (dates existed only for companies alive today).

## What changes
Only the earnings-date coverage. Dates = first run (`earn_dates.json`, ticker match) **plus** `earn_dates_more.json`
(name match to SEC company IDs, kept only if the company filed 10-K/10-Q/8-K at ≥ 2.5 per year during the years
the stock traded; dates restricted to those years). Nothing else changes: same entry, stop, costs, portfolios
(EG10, EG30), periods (dev 2005–16, val 2017–25, 2026 sealed) and the same 5-item pass bar with Holm over 2.

## Reported before any verdict
- Coverage: stocks with dates, and how many of them are delisted (first run: 4 of ~2,300).
- Trade-level mean R for delisted vs still-listed companies' earnings gaps.

## Decision rule
- If EG30 passes all 5 items → candidate for the next version; final check on 2026 (one time), then live paper trading.
- If it no longer beats SPY in both periods → the stand-alone edge was survivorship; the signal stays a candidate
  ranking input only.
No changes to rules after seeing results. Live app unchanged (frozen to Jan 29, 2027).
