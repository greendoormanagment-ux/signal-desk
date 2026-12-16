# Pure momentum ranking — results (run 2026-11-21)

Pre-registered in `momentum-preregistration.md` (locked before the run). EODHD all-US data incl. delisted stocks:
10,502 files → 6,139 ever tradable → **5,671 after cleaning** (2,856 delisted, 456 dropped as unrepairable).
Development 2005–16 · validation 2017–25 · **2026 sealed (not loaded)**. SPY and stocks on total return (dividend-adjusted).
Engine check: the array version matches `systems.momentum_open` exactly on a 400-stock sample (max difference 1e-15).

## Verdict: ❌ all four candidates FAIL every item of the pass bar

| | Dev 2005–16 CAGR | Max DD | Val 2017–25 CAGR | Max DD | Bootstrap > 0 (val) | Ahead in 3-yr windows | Val at 0.20% cost |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **SPY** | **7.5%** | −55.2% | **14.9%** | −33.7% | – | – | – |
| M1 all-US top 10 | −10.9% | −84.7% | 0.5% | −62.8% | 12% | 8% | −0.9% |
| M2 S&P 500 top 10 | 0.4% | −72.7% | 8.9% | −49.0% | 16% | 31% | 7.6% |
| M3 all-US top 20 | −3.5% | −73.8% | 8.0% | −53.8% | 31% | 20% | 6.6% |
| M4 80% SPY + 20% M1 | 4.3% | −60.3% | 13.1% | −36.9% | 26% | 19% | 12.7% |

Holm-adjusted p = 1.0 for all four. Turnover ≈ 5× a year.

**Info only (not judged, run after the verdict):** broader S&P momentum, closer to the academic version, also trails SPY —
top 50: 3.9% / 10.2% (dev / val), top 100: 5.5% / 10.4%.

## Why it fails
- **All-US picks are lottery tickets.** The median pick had risen ~260% in the prior year (top 1%: 2,400%+). On average
  those picks returned ≈ 0% the next month (+0.25%), and a 10-stock basket of them swings wildly — −44% in Sept 2008,
  −28% in Nov 2025. High volatility with no average gain = negative compounding.
- **Momentum crashes at turning points.** S&P top 10: 2008 −60% vs SPY −37%; then lagged the 2009 rebound (+8% vs +26%).
  It also lagged in 2016–17 and 2020–21 when leadership rotated.
- **It wins some years** (2012, 2022, 2025) but not enough to make up for the crashes.
- Consistent with Round 3 Gate 2 (free data, S&P 500, 2017–25): momentum behind SPY. This run adds 2005–16 and delisted
  stocks — and the early years are worse, not better.

## Known limits
- Delisted stocks are valued at their last close (no −100% for bankruptcies) — this *flatters* momentum, so the real result is no better.
- Some duplicate listings of the same company under two tickers (e.g. INFI / INFIQ) can double a position — rare.
- The $20M/day liquidity floor is in nominal dollars.

## Decision
Rule register: "Pure momentum ranking" → **❌ failed (2026-11-21)**. Not adopted; the live app is unchanged (frozen to Jan 29, 2027).
Next in line: earnings-gap refinement (best Round 1 system), then core SPY + satellite with whatever survives.
