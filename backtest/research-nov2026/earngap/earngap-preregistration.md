# Earnings-gap system (SEC dates) vs SPY — pre-registration (locked 2026-11-21, before the run)

Rule register: "Earnings gap as its own entry setup". Round 8f T5 (11/16): +1.2R per trade with the original stop
(earnings dates from SEC), never tested as a stand-alone system vs SPY. The price-only version (same day, `gap-latest.md`)
had a real trade edge (+0.7R / +0.95R) but its portfolio trailed SPY. This test adds the earnings-date condition.
Playbook §0: development 2005–16, validation 2017–25, **2026 sealed**.

## Data
- EODHD all-US, 5,671 stocks incl. delisted (same pickle as the momentum and gap tests).
- Earnings dates = SEC 8-K filings with Item 2.02 (`fetch_earn_dates.py`, original 8-Ks only, no 8-K/A). Only companies
  still registered with the SEC today can be matched to a ticker → **survivorship limit** (same as T5); coverage reported.
  A date counts only if it falls inside the stock's cleaned price history.

## Entry (T5 rule, unchanged) — signal at the close, buy the next open
Earnings filing on that day or the session before · open ≥ 4% above the prior close · volume ≥ 2× the 50-day average ·
close in the upper half of the day's range · close above the 50-day and 200-day · market gate not CORRECTION/UNKNOWN ·
price ≥ $5 · 50-day dollar volume ≥ $20M. Stop = max(gap-day low, close × 0.92). Exit = original stop (`stop="fixed"`).

## Candidates (2, Holm-corrected)
| ID | Portfolio |
| --- | --- |
| EG10 | 10 slots, 1% risk, max 20% per position (Round 8 standard) |
| EG30 | 30 slots, 0.33% risk, max 6.7% per position (added because the price-only test showed 10 slots is mostly luck of which signals fill the slots) |
Both: idle money in SPY, 0.07%/side + Round 8 liquidity slippage, median of 10 random same-day orders.

## Pass bar (all must hold, vs SPY total return)
1. Portfolio CAGR beats SPY in development **and** validation.
2. Validation monthly block bootstrap: ≥ 80% above zero and Holm-adjusted p < 0.05.
3. Max drawdown no worse than SPY's + 5 points, each period.
4. Still beats SPY in validation at 0.20%/side.
5. Trade level: ≥ 300 trades per period; development mean R > 0 with 95% clustered interval above 0; validation mean R > 0.

Fail any item = fail. Live app unchanged (frozen to Jan 29, 2027).
