# Gap-up system (price-only) vs SPY — results (run 2026-11-21)

Pre-registered in `gap-preregistration.md`. EODHD all-US, 5,671 stocks incl. delisted · dev 2005–16 · val 2017–25 ·
2026 sealed. T5 entry without earnings dates (any qualifying gap), original stop, Round 8 portfolio with idle money in SPY.
Code: `run_gap.py` (reuses the Round 8 engine; smoke-tested on 150 stocks first).

## Verdict: ❌ both candidates FAIL the pass bar — but the trades have a real edge

### Trade level (after costs, two-way clustered 95% intervals)
| | Dev trades | Dev mean R [95%] | Val trades | Val mean R [95%] | Val at 0.20% cost | Win % | Median R |
| --- | --- | --- | --- | --- | --- | --- | --- |
| G1 gap ≥ 4%, 2× vol | 3,440 | **+0.51** [+0.17, +0.85] | 4,504 | **+0.70** [+0.26, +1.14] | +0.62 | 14–15% | −1.0 |
| G2 + close ≥ 5% up, 3× vol | 2,465 | **+0.66** [+0.25, +1.07] | 2,961 | **+0.95** [+0.36, +1.53] | +0.88 | 15% | −1.0 |

Positive in both periods, intervals above zero, survives stress costs. Same shape as T5 (+1.2R with SEC earnings dates):
most trades lose 1R; a few very large winners pay for everything.

### Portfolio (10 slots, 1% risk, idle SPY; median of 10 same-day orders)
| | Dev CAGR | Max DD | Val CAGR | Max DD | Bootstrap > 0 | Val CAGR range across orders |
| --- | --- | --- | --- | --- | --- | --- |
| **SPY** | **7.5%** | −55.2% | **14.9%** | −33.7% | – | – |
| G1 | 4.7% | −59.3% | 6.7% | −52.0% | 8% | −0.7% to 24.6% |
| G2 | 4.4% | −62.0% | 12.8% | −43.7% | 43% | 10.4% to 21.6% |

Failed items: 1 (SPY not beaten), 2 (bootstrap, Holm p = 1.0), 3 (drawdown), 4 (stress cost). Item 5 (trade level) passes.

## Exploratory follow-up (NOT pre-registered — chosen after seeing the result above)
More slots with smaller positions, to catch more of the rare winners (total risk kept at 10%):

| | Dev CAGR (range) | Val CAGR (range) | Val max DD | Bootstrap > 0 |
| --- | --- | --- | --- | --- |
| G2 · 10 slots | 4.2% (0.9–6.2) | 12.8% (10.4–21.6) | −44.6% | 43% |
| G2 · 30 slots | 5.8% (4.7–6.5) | 13.8% (11.5–18.1) | −41.0% | 44% |
| G2 · 50 slots | 5.7% (5.1–7.1) | 14.1% (11.8–20.1) | −35.3% | 49% |

More slots make results steadier and drawdowns smaller, and validation gets close to SPY — but **no setting beats SPY
in development** (best 5.8% vs 7.5%), so nothing qualifies.

## What it means
- Big gap-ups on heavy volume **are** followed by outsized winners often enough to pay — a real, repeatable signal.
- As a stand-alone portfolio it still doesn't beat simply holding SPY: the winners are rare, and the losers plus the
  time spent in losing positions eat the edge.
- Best use is probably as a **ranking/entry input** inside the next-version package (Round 8f: "re-test with the
  original stop"), not as its own system.
- Still open: the **SEC-dated earnings-only** version as a portfolio (needs the SEC contact set up), which T5 showed
  is stronger per trade (+1.2R).

## Known limits
Gaps include non-earnings news · delisted stocks valued at last close (flatters) · same-day order changes results a lot
(ranges shown) · the exploratory table used validation data already seen at trade level.

Rule register: "Earnings gap as its own entry setup" — price-only stand-alone system ❌ (2026-11-21); trade-level edge
confirmed on all-US incl. delisted. Live app unchanged (frozen to Jan 29, 2027).
