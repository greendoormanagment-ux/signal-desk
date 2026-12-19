# SPY timing test (research #1) — results (run 2026-12-19)

Pre-registered in `backtest/spy-timing-preregistration.md` (locked on GitHub before the run). Code: `scripts/backtest/run_spy_timing.py`. SPY, QQQ, TLT total-return daily prices (EODHD); cash at the Treasury's average T-bill rate (previous month's figure, no look-ahead). Switches at the next open, 0.05% per side.

## Verdict: ❌ all four FAIL — they cut the crashes, but give up too much return

| | Dev 2005–16 CAGR | Max drop | Val 2017–25 CAGR | Max drop | Sharpe dev / val | Time in SPY | Switches a year |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **SPY (hold)** | **7.4%** | −55.2% | **15.0%** | −33.7% | 0.39 / 0.72 | 100% | 0 |
| T1 10-month average | 7.9% | **−20.1%** | 9.1% | −24.9% | 0.56 / 0.57 | 80–82% | 1–2 |
| T2 200-day average | 5.1% | −24.4% | 11.1% | **−19.3%** | 0.38 / 0.73 | 78–83% | 5–7 |
| T3 absolute momentum (else TLT) | 8.3% | −26.6% | 8.0% | −33.7% | 0.51 / 0.39 | 83–84% | ~1 |
| T4 Signal Desk gate | 3.2% | −38.0% | 13.0% | **−19.1%** | 0.20 / 0.81 | 82–85% | 5–8 |

Checks (both periods required): (a) drop ≥ 10 pts smaller · (b) return within 1.5 pts/yr · (c) Sharpe ≥ SPY · (d) neighbouring settings also pass (a).
- T1: (a) ✗ (val −24.9% vs needed −23.7%) · (b) ✗ (val −5.9 pts) · (c) ✗ · (d) ✗
- T2: (a) ✓ · (b) ✗ (dev −2.3, val −4.0) · (c) ✗ · (d) ✗
- T3: (a) ✗ (no help in 2020 or 2022) · (b) ✗ · (c) ✗ · (d) ✓
- T4: (a) ✓ · (b) ✗ (dev −4.2, val −2.1) · (c) ✗ (dev) · (d) ✓
No variant beat SPY's return in both periods.

### The three big declines (SPY peak to trough)
| | 2008–09 | Feb–Mar 2020 | 2022 |
| --- | --- | --- | --- |
| SPY | −55.2% | −33.7% | −24.5% |
| T1 10-month | **−3.6%** | −11.8% | −16.9% |
| T2 200-day | −12.8% | −19.0% | −9.6% |
| T3 abs. momentum | +1.1% | −33.7% | −25.7% |
| T4 Signal Desk gate | −35.4% | −15.9% | −13.5% |

Neighbouring settings (reported): T1 8-month 8.9% / 11.6% (drop −18.6% / −24.9%); T1 12-month 7.2% / 11.0%; T2 150-day 5.4% / 10.3%; T2 250-day 5.1% / 9.9%. 2026 context (Jan–Oct, already used): SPY +15.4% annualized; T1 +2.5%, T2 +12.0%, T3 +15.4%, T4 +13.2%.

## What it means
- **Timing SPY really does shrink crashes** — 2008 went from −55% to −4% (T1) or −13% (T2). That part is real and repeatable.
- **The price is paid after the crash.** Each rule is out of the market during the fastest part of the rebound (2009, spring 2020) and gets whipsawed in choppy years. In 2017–25 that cost 2–7 points a year — far more than the bar allows. Worst 12-month stretch vs SPY: −34 to −68 points, depending on the rule.
- **Our own gate (T4)** was the best in 2017–25 (13.0% vs 15.0%, drop −19% vs −34%) but poor in 2005–16 (3.2%): it switches 5–8 times a year and the 2008 decline was slow enough to catch it repeatedly. As a stock-buying filter it works (it only blocks *new* buys, and idle money stays in SPY); as a rule for selling SPY itself it does not.
- **Practical takeaway:** for money that isn't in Signal Desk trades, **holding SPY (or an S&P fund) is still the best tested choice.** A timing rule is only worth it for someone who values a smaller worst drop more than 2–7 points a year of return — a personal choice, not a data win.

## 3-number scorecard (best by return in 2017–25: T4)
Gap to SPY: −4.2 / −2.1 pts a year · R per trade: n/a · worst drop: −38.0% / −19.1% (SPY −55.2% / −33.7%).

**Limits:** no international ETF in the data (dual momentum's international leg not tested); cash rate is a monthly Treasury average; taxes ignored.

Test counter: **20** families. Rule register updated. Next research: low-volatility stocks (`OPEN-ITEMS.md`).
