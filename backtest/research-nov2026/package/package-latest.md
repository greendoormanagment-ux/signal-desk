# Next-version package vs SPY — results (run 2026-11-22)

Pre-registered in `package-preregistration.md` (saved to OneDrive before the run). Breakouts + earnings-day gaps, original
stop + Stage 4 exit, no 7.5% rule, no +20% selling, earnings gaps first in the same-day order, idle SPY, all-US incl. delisted.

## Verdict: ❌ no size passes — the package roughly MATCHES SPY, it doesn't beat it

| | Dev CAGR | Max DD | Val CAGR | Max DD | Bootstrap > 0 | Val at 0.20% | Range across orders (val) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **SPY** | **7.5%** | −55.2% | **14.9%** | −33.7% | – | – | – |
| P10 (10 positions) | 7.2% | −57.0% | 14.8% | −38.8% | 58% | 14.2% | 8.3% to 21.5% |
| P20 (20 positions) | 8.1% | −55.8% | 13.2% | −35.8% | 43% | 12.6% | 7.1% to 16.4% |
| P30 (30 positions) | 6.7% | −57.2% | 12.9% | −38.9% | 32% | 12.4% | 9.2% to 16.4% |

Holm p = 1.0 for all three. Item 5 (trade level) passes: dev +0.92R [+0.64, +1.19] (n 9,605), val +0.67R (n 10,002).

## The important part: breakouts dilute the earnings gaps (context — NOT pre-registered, not judged)
| Annual return (median of 10 orders) | 10 positions dev / val | 20 positions dev / val | 30 positions dev / val |
| --- | --- | --- | --- |
| Breakouts only | 7.0% / 5.7% | 6.4% / 7.6% | 6.4% / 9.9% |
| Earnings gaps only | 8.7% / 15.1% | **10.2% / 17.2%** | 9.2% / 15.4% |
| Both (the package) | 7.2% / 14.8% | 8.1% / 13.2% | 6.7% / 12.9% |
| SPY | 7.5% / 14.9% | | |

Per trade: breakouts +0.91R / +0.58R, earnings gaps +0.96R / +0.98R (dev / val). Breakouts are three times as many
signals and they fill the slots with weaker trades. In both periods, **earnings gaps alone did better than the package**.

## What it means
- The best combination of everything tested so far ≈ SPY's return with a similar drawdown. Not a winner.
- **Breakouts are the weak link**: they trail SPY badly on their own (5.7–9.9% a year in 2017–25) and drag the package down.
- **Earnings gaps alone** are the strongest result yet (20 positions: +2.7 / +2.3 pts a year over SPY), but 20 positions was
  chosen *after* seeing these numbers — it must be pre-registered and confirmed, ideally on the sealed 2026 data, before it
  counts. The pre-registered earnings-gap test (10 / 30 positions, 11/21) narrowly failed on statistics.

## Next
1. Pre-register "earnings gaps only, 20 positions" and test it on the sealed 2026 data (one shot) — the cleanest confirmation left.
2. Core SPY + satellite with earnings gaps as the satellite.
3. Rethink breakouts' role: as a watchlist / information, not an automatic BUY.
Live app unchanged (frozen to Jan 29, 2027).
