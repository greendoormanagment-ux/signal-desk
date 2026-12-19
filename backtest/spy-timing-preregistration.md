# SPY timing test (research #1) — pre-registration (LOCKED 2026-12-19, before any result was run)

**Why.** 16 strategy families (Nov 21–23) found nothing that beats SPY reliably; the strongest findings were about the market filter and exits, not picking. This test asks the simpler question: **can a rule that holds SPY in good markets and steps aside in bad ones give about SPY's return with much smaller crashes?** That is the realistic way to "beat the bar": same money, smoother ride.

## Data
EODHD daily ETF prices, adjusted for splits and dividends (total return): SPY, QQQ, TLT. Cash earns the US Treasury's monthly average interest rate on marketable Treasury bills (fiscaldata.treasury.gov), accrued daily (rate ÷ 252). FRED was not reachable from this session; the Treasury average lags market bill yields slightly — noted, same for every variant.
Indicators warm up on 2003–04. **Development 2005–2016 · validation 2017–2025.** 2026 (Jan–Oct) is already used → shown as context only, never judged.

## Variants (each vs SPY buy-and-hold; one Holm-free family of four deterministic rules)
| | Rule | Checked | When out of SPY |
| --- | --- | --- | --- |
| T1 | **10-month average** (Faber): month-end SPY close above the average of the last 10 month-end closes → hold SPY | last trading day of each month | cash |
| T2 | **200-day average**: SPY close above its 200-day simple average → hold SPY | every day | cash |
| T3 | **Absolute momentum** (dual momentum without the international leg — no international ETF in the data): SPY's 12-month total return above cash's 12-month return → hold SPY | last trading day of each month | long Treasuries (TLT) |
| T4 | **Signal Desk's own market gate**: hold SPY unless the gate reads CORRECTION (SPY + QQQ, the app's exact rule as in `engine.market_status`) | every day | cash |

All switches happen at the **next trading day's open**. Cost: **0.05% per side** on every switch. No leverage, no shorting.

## Measures (every variant and SPY, each period)
CAGR · max drawdown · Sharpe (excess over cash) · time in SPY · switches per year · worst 12-month stretch vs SPY · the 2008, 2020 and 2022 declines (peak-to-trough for each).
**3-number scorecard:** gap to SPY (pts a year) · (no R per trade — not a trade system) · worst drop.

## Verdict — "smoother ride, SPY-like return" (all required, in BOTH periods)
- (a) max drawdown at least **10 points shallower** than SPY's;
- (b) CAGR no more than **1.5 points a year below** SPY's;
- (c) Sharpe **at least SPY's**;
- (d) robustness (T1, T2 only): the neighbouring settings (8 and 12 months for T1; 150 and 250 days for T2) also meet (a) in both periods — a rule that works only at one exact setting is luck.

**PASS** = every item → a candidate for how money that isn't in Signal Desk trades is held (next version, Tony decides). **FAIL** = (a) or (b) missed in either period. **INCONCLUSIVE** otherwise.
Also reported, not judged: does any variant **beat** SPY's CAGR in both periods?

## Guardrails
No changes after results; results that show no effect are reported. Test counter: +4 families → **20**. Nothing changes in the live test (ends Jan 29, 2027). Taxes ignored (the accounts in use are tax-advantaged).
