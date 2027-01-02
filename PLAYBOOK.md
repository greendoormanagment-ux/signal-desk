# Signal Desk Playbook

_The one page Claude reads before analyzing any stock or position for Tony. **Rules decide. Data explains. Research validates.** No guessed weights, no invented probabilities; a new signal earns a role only by proving itself on unseen data, otherwise it stays info only. **No signal earns authority until it earns it through out-of-sample evidence** — that includes RS, moving averages and footprints. A great backtest found mid-test waits for the next version; the live test is never changed._
_Last updated: Jan 2, 2027 · app v2.16.7 · live test Nov 2, 2026 → Jan 29, 2027 (execution-discipline test) · every rule tracked in `backtest/rule-register.md`_

## 0. How Signal Desk improves (agreed 11/11/2026 — read first)
- **Data builds our own style.** O'Neil, Weinstein and the chandelier stop were only a starting point; no author's rules are protected. So far the data has made the system simpler than O'Neil: original stop, no selling on warning signs or before earnings, let the winners run.
- **Champion vs challenger.** The live rules are the champion. A challenger is tested **one change at a time**, with its rules **locked on GitHub before it runs**, built on 2005–16 and checked on 2017–25. It replaces the champion only if it is clearly better in both. Otherwise the champion stays.
- **The burden of proof runs both ways.** Inherited rules must earn their place too: every rule the app uses is in `backtest/rule-register.md` with its evidence (supported / failed / not proven / untested / info only). An untested rule gets a test date; a new instruction is added there before it ships.
- **Test bigger alternatives, not only tweaks.** Whole systems compete on the same data and the same bar: **SPY buy-and-hold (the bar to beat — if Signal Desk can't beat it after costs, SPY wins)**, pure momentum ranking, core SPY + Signal Desk satellite.
- **Rules interact.** After several accepted changes, the whole new package is re-tested as one system before it goes live.
- **Protect the out-of-sample data.** 2017–25 has now been checked many times, so it is no longer fully "unseen". **2026 data is held back** as a final one-time check for the next version, and the live test is the ultimate out-of-sample test.
- **What "better" means (fixed):** 1) return vs SPY after costs, 2) max drawdown, 3) consistency across years and market regimes. When results are close, **the simpler rule wins**.
- **Results that show no effect count.** They are reported, never dropped, and an inconclusive result is not permission to lower the standard.
- **Live changes:** only by a dated amendment, decided by Tony on the data (e.g. v2.16.3). The colleague reviews and advises; good ideas from anyone are taken on their merits.

## 1. How to analyze a stock (every time, in this order)
1. **Market regime first.** SPY/QQQ vs 50-day + distribution days (app's gate: UPTREND / PRESSURE / CORRECTION). Also note: S&P vs its 200-day; failed index breakout (closed back under a high it just broke); leaders vs average stock (SPY vs RSP). PRESSURE or worse → new buys are **paper only**.
2. **Leadership.** Is it a leader? RS vs S&P (Mansfield + 3-month in the app; 12-month-skip-1 is the best-proven measure), distance from 52-week high (want ≤ 25%, ideally ≤ 15%), Minervini Trend Template (§3).
3. **Fundamentals.** Latest-quarter EPS ≥ +25% vs year-ago (SEC data; if > 100%, check for one-time items); sales growth; next earnings date (no new buys within 14 days).
4. **Setup.** Breakout (close above pivot on ≥ 1.4× volume, ≤ 5% extended) is the strongest-evidence entry. Pullback-to-50-day is the weakest — apply the §5 lessons. Before 4 PM ET volume is partial → treat as WATCH; rescan after the close (24-hour rule).
5. **Risk.** 1% of account per trade; stop ≤ 8% below entry, placed on fill, never lowered. Stop rule A2: original stop until +1R → breakeven → at +2R trail = max(breakeven, high since entry − 3×ATR).
6. **Crowding.** Same sector AND same theme (e.g. AI infrastructure spans Technology + Industrials + Utilities). Flag 3+ positions in one theme.
7. **Lessons check.** Compare with §5 and the mistake tally (§12) — does this look like a past mistake? Check the calendar (§10) and, for holdings, the sell (§7) and earnings (§8) playbooks.
8. **Straight take.** Buy real / buy paper / watch / pass / hold / trim / sell — with the one or two reasons that matter most. No financial-advisor disclaimers (Tony decides).
9. **Log the call** in the scorecard (§13) with a confidence level, so it can be graded later.

## 2. Evidence ranking of technical signals (academic + practitioner)

| Strength | Signal | Where it lives |
|---|---|---|
| Strong | Trend following / market regime (cuts drawdowns) | Market gate; v3 Layer 1 |
| Strong | Relative strength, 12-month-skip-1 momentum (beware momentum crashes) | RS check (10 pts today — underweighted) |
| Strong | Nearness to 52-week high | Pivot / breakout |
| Moderate | Post-earnings drift (earnings gaps) | Not in the app yet (v3) |
| Moderate | Volume confirmation | Breakout ≥ 1.4× |
| Weak-moderate | Short-term reversal (buying dips) — small edge, eaten by costs | Pullback entry |
| Weak | RSI, MACD, Fibonacci, candlesticks, most chart patterns | RSI = 10 pts (should be info only) |

Key sources: O'Neil *How to Make Money in Stocks*; Minervini *Trade Like a Stock Market Wizard*; Gray & Vogel *Quantitative Momentum*; Aronson *Evidence-Based Technical Analysis*; Bodie-Kane-Marcus *Investments*; Clenow *Stocks on the Move*; Jegadeesh & Titman 1993; George & Hwang 2004; Moskowitz-Ooi-Pedersen 2012; Daniel & Moskowitz 2016.

## 3. Author rules to test (exact, from public sources)
**Minervini Trend Template** — price > 150-day and 200-day · 150-day > 200-day · 200-day rising ≥ 1 month (ideally 4–5) · 50-day > 150-day and 200-day · price > 50-day · price ≥ 30% above 52-week low · price within 25% of 52-week high · (book) RS rating ≥ 70.
**Gray & Vogel Quantitative Momentum** — largest ~1,500 stocks, drop least-liquid 15% · rank by 12-month return skipping the last month · prefer "smooth" momentum (frog in the pan: many small up days beat a few big jumps; ID = sign(12-1 return) × (%down days − %up days), lower is better) · monthly rebalance · ~50 stocks equal weight.
**Clenow Stocks on the Move** — rank by 90-day exponential-regression slope (annualized) × R² · buy only when S&P > 200-day · stock > 100-day, no 15%+ gap in 90 days · size by ATR (volatility).
Status: queued for the November backtest. None changes live rules until it passes.

## 4. What the backtests have shown so far (Rounds 1–7, Oct 2026)
- Free price data hides failed/delisted companies → results look too good (survivorship bias). Fair tests need delisted stocks (EODHD, Gate 3).
- On S&P 500 stocks with realistic next-day fills and costs, 2017–2025: **momentum rotation ≈ 8%/yr vs SPY 12.7%** (−45% max drawdown); **pullback system ≈ 8%/yr**, 62% winners but tiny gains per trade. Neither showed a robust edge vs SPY.
- The live app's own leader-breakout rules have **not** had a fair test yet — that's the Gate 3 / November job.
- Pass bar for any change: tune on 2005–2016, judge on 2017–2025; higher average gain per trade after costs, drawdown no worse, works on unseen years. Beating SPY is not required. Add one change at a time.
- **Round 4 (10/20, free data, S&P point-in-time; tune 2017–21, judge 2022–25):** 17 one-at-a-time changes to the live rules: sell signals, v3 leadership gates, regime sizing, breakouts only, trend template. **None passed.** Automatic sell signals cut winners more than they saved, and all four together ≈ 0%/yr. Blocking every buy in PRESSURE wrecked returns. Regime sizing trimmed drawdown slightly but cost return. The trend template was the best entry filter (avg R 0.10 → 0.18 in the judge years) but failed on drawdown. The v3 "all layers" package did *worse*.
- **Round 5 (10/22, same data):** can it beat SPY?
  - **Cash drag is not the gap.** The system is in stocks ~85% of the time, so idle cash in SPY added only ~1 pt/yr.
  - **Letting winners run is the biggest lever.** Original stop only, with no trail, gave judge 14.0%/yr vs SPY 9.3%, and was the best stock version in 2026.
  - **Nothing is consistent.** Every version lagged SPY by 3–12 pts/yr in 2017–21 (a mega-cap-led bull market). The best combination (trend template + original stop) beat SPY in 79% of 2022–25 resamples but lagged by 8 pts/yr in 2017–21.
  - Round 1's combined breakout + earnings-gap + pullback system was **survivorship**: only 2–3.5%/yr on the fair list.
  - **No version beats SPY yet.**
- **Round 6 (10/22): find the best SMALL combination.** The search covered 288 combinations of 5 blocks: entry filter, setups, exit, market rule, and buy-back after a sale (off / standard / early). Each combination was chosen on the tune years only, and the top 3 were judged on unseen years against a higher bar.
  - **Free data:** "EPS & sales + original stop + climax sell + early buy-back" passed (+1.1 pts/yr vs SPY in 2022–25).
  - **EODHD data:** that winner **fell apart** (−3.2 pts/yr in 2005–16). EODHD covers 2005–2025, 951 S&P stocks, and 95% of members fully covered, delisted companies included.
  - **Nothing passed on the real data.** The best combination was **trend template + breakouts only + original stop + only buy when the S&P is above its 200-day**: 12.3%/yr vs SPY 7.5% in 2005–16 (it mostly stayed out of 2008), and 14.2% vs 14.9% in 2017–25. It made only 118 trades in 12 years, and most of its edge came in 2009–12, so treat it as thin.
  - **Today's live rules:** −1.6%/yr in 2005–16 (−6.9 vs SPY) and −4.8 vs SPY in 2017–25.
  - **Buy-back after a sale hurt** on the real data, in both versions and with every exit: −1.3 to −3.1 pts/yr. Stocks that broke down tended to keep breaking down.
  - Free-data winners are not trustworthy: the same rules swung ~4 pts/yr between two free runs on refreshed data.
- **10/22 re-check on REPAIRED data** (Round 7 found unadjusted splits, bad prints and spliced tickers in 1 of 6 EODHD files; `backtest/round6-clean-latest.md`, price rules only): the 'best' combination above **dropped from +6.1 to +0.2 pts/yr** in 2005–16, so part of its edge was bad data. One combination passed the bar: **live price rules + breakouts only + original stop + half size when the market isn't UPTREND + standard buy-back** (2017–25: 17.4%/yr vs SPY 14.9%, 92% of resamples ahead, DD −31.9% vs −33.7%). Its no-buy-back twin was only +0.8 in 2005–16, and buy-back hurt on average, so treat it as a lead to paper-trade, not proof. Today's rules: −8.2 / −7.9 vs SPY.
- **Round 7 (10/22): thinkorswim studies + Fibonacci** (`backtest/round7-latest.md`). 29 studies at default settings, any stock and uptrend-only, were scored against a random stock bought the same day. **1 of 74 passed the 2005–16 screen** (Ichimoku cloud break, uptrend: +0.4% per 3 months), and it **reversed in 2017–25**. **Fibonacci levels did no better than made-up levels** (38.2/50/61.8/78.6 vs 30/44/56/70; Fib was slightly worse). Breakout-style studies (Donchian, Bollinger and Keltner breaks) lagged random stocks. Indicators don't pick stocks; trend, exits and market exposure are what move results.
- **Round 8 · session 1 (11/06, all US stocks, `backtest/round8a-latest.md`):** 5,671 tradable US stocks 2005–2025 (2,856 later delisted), point-in-time eligibility, liquidity-scaled costs, two-way clustered statistics, regime splits. **(1) Original stop beats the A2 trail — confirmed, strongly:** better in every universe, both periods and every market regime (all US judge −11.9 → −5.2 pts/yr vs SPY; mean R 0.09 → 0.63, clustered intervals don't overlap). **(2) Breakouts only — supported, not proven** (+1 pt/yr all US, +6.7 S&P, −1 non-S&P; intervals overlap). **(3) A stronger market rule — not confirmed:** a little less drawdown, no return gain. **Signal Desk fits big companies:** S&P members matched SPY (+0.1) and beat equal-weight RSP by ~4 pts/yr in 2017–25; non-S&P stocks lagged SPY by ~7–8 pts/yr. Median trade ≈ −1R, 25–30% winners — a few big winners carry it, so long losing streaks are normal. Clustering widened the confidence intervals 1.4–4.3× (the colleague's point). Nothing changes the live test; the original stop is the leading change for the next version.
- **Round 8 · session 2 (11/11, footprints, `backtest/round8b-latest.md`, judged by the locked `footprint-test-rules.md`):** on live-rule breakouts (all US, 12,960 development / 12,291 validation trades), **no footprint adds value**. Up/down volume, accumulation/distribution, closing strength and biggest-volume day: a +0.15R improvement is ruled out (FAIL). Pocket pivot (+0.05R) and volume dry-up (only 2.5% of breakouts): INCONCLUSIVE. Reason: 82–86% of breakouts already show buying footprints, so they can't separate good breakouts from bad. The footprints panel stays info only; nothing goes into the rating or score.
- **Round 8 · session 2b (11/11, trend filters + colleague's questions, `backtest/round8c-latest.md`, pre-registered):** 21-day average, 12-1 momentum and earnings-gap drift add nothing on top of a breakout (2 FAIL, 1 INCONCLUSIVE) — **none of the 9 extra filters tested (6 footprints + 3 trend) passes; no more filters.** Best version (original stop): the **top 5% of trades make 114–146% of all profit** (without them it loses), longest losing streak 62–150 signals → never cut winners early, never skip signals in a losing streak. S&P vs non-S&P per trade: +0.54R in 2005–16 (p 0.0002), +0.05R in 2017–25 (p 0.72) → S&P-only not established. **Biggest lever found: which signals win the 10 slots** — trades actually taken averaged +2.34R (S&P) vs +0.43R (non-S&P) from similar signal averages. The data-driven score should be built as a ranking tool for the slots.
- **Exit ACTION rules (11/11, `backtest/round8d-latest.md`, pre-registered, SEC earnings dates):** sell half on warning signs, raise the stop on warnings, and sell half before earnings **all lower R per trade** in both periods and under both stops (Holm p < 0.0001; live A2: −0.02 to −0.11R/trade; original stop: −0.17 to −0.83R/trade, the stop-raise keeps only ~10% of the top winners' profit). They cut the big winners. **Next version: these become information only, not instructions.** The live test keeps v2.16 as is through Jan 29.
- **Round 8 · session 3 (11/16, live buy rules, `backtest/round8f-latest.md`, pre-registered):** 1.4× volume and max 5% above the pivot stay; EPS ≥ 25%, the 14-day earnings block and the 24-hour rule not proven (the 24-hour rule lowers returns).
- **Nov 21–23 test marathon (16 strategy families, `backtest/research-nov2026/`, all-US incl. delisted):** nothing beats SPY reliably. Best version (breakouts + earnings gaps, original stop + Stage 4, current gate, 20 positions, idle SPY) ≈ SPY (7.3% vs 7.5% in 2005–16, 13.5% vs 14.9% in 2017–25). Earnings-day gaps are the strongest per trade (+1R) but failed the sealed 2026 check; breakouts are the weak link. Proven and kept: the market gate (worth 4–5 pts a year), the Stage 4 exit, no profit-taking at +20%. Failed: momentum ranking, quality/value styles, stricter pullbacks, volatility sizing, "bottom leaders". Next research: `OPEN-ITEMS.md`.
- **Where the evidence points (Rounds 4–7 agree):** (1) breakouts only beats breakouts + pullbacks;
  (2) the A2 trail is the worst exit, and the original stop alone is the best;
  (3) a market rule (S&P above its 200-day, or half size when the gate isn't UPTREND) protects in crashes;
  (4) entry filters (trend template, EPS) and chart studies add little once those three are in place.

  No version beats SPY in a strong bull market. **Signal Desk is a risk manager and discipline tool, not a market-beater.** The honest setup is a core in SPY and Signal Desk as a smaller satellite whose value shows up mostly in bad markets.
- **Private EODHD copy:** 2003–2026 daily prices for 979 of 993 S&P members since 2004, delisted names included. It is kept privately offline, not in this repo (EODHD's licence forbids republishing). Future rounds can use it with no subscription.

## 4a. Day-30 live test (9/29 → 10/29) — results and decisions
**Results (12 trades: 5 real, 7 paper).**
- **Every trade was a pullback.** Not one breakout triggered in 30 days: the market spent almost the whole month in PRESSURE and few stocks made new highs. The test never exercised the setup with the best evidence.
- **Closed: 6 losses, −5.3R** (real −$1,303, paper −$3,979). Four of them were pullbacks stopped out on the same day (10/22) when the market dropped: one correlated hit, not four separate bad picks.
- **Open at day 30: about +6.1R** (LLY ×2 ≈ +2R each, BP and XOM ≈ +1.5R, TGT −0.4R, AMZN −0.8R). **Net ≈ breakeven (+0.06R per trade).** Far too few trades to judge returns.
- **Market gate:** 10 of 12 trades were entered in PRESSURE. UPTREND scans beat the S&P over 10 days 64% of the time (11 scans); PRESSURE scans 13% (226 scans). Small UPTREND sample, same direction as the backtests.
- **The 100-point score had no predictive power:** correlation with the 10-day result ≈ 0.06 over 316 scans. Scores 80+ did a little better (32% beat the S&P vs ~12%, 29 scans). _Original baseline, kept as is: these day-30 numbers counted repeat scans of the same stock as independent. They will be re-checked with clustered statistics in Round 8, and both versions kept so the change is documented._
- **BUY scans beat DON'T BUY scans by ~3 pts over 10 days** (−1.4% vs −4.6% vs the S&P) — a slight edge in the right direction.
- **Rules followed: 83%** (target 90%+). Misses: FCX (paper) and MRVL (real buy while the gate read PRESSURE, −1.23R). Rule-break trades averaged −1.11R vs −0.77R when the rules were followed.

**Decisions (built into v2.16, 10/29):**
1. **Breakouts only.** Pullbacks show WATCH (info only) with the exact buy point.
2. **The market gate is hard to ignore.** A BUY when the gate isn't UPTREND shows "PAPER ONLY"; tapping I BOUGHT IT asks first and logs a rule break.
3. **Stops: keep A2 live, compare with the original stop.** Position Review shows the "shadow" original stop; decide with the next test's data. (KNSA: A2's breakeven step saved ~1R — the original stop would also have been hit.)
4. **Sell side gives exact actions:** one ACTION line (price + share count), "raise the stop" = just under the lowest low of the last 5 trading days (never lower), I RAISED MY STOP writes Current Stop to the sheet.
5. **Retire the guessed score** after Round 8: replace it with a data-driven 0–100 score plus odds from similar past setups (one formula, checked on unseen years).

**Next live test: Nov 2, 2026 → Jan 29, 2027 (about 60 trading days).** Rules frozen at v2.16. Real money only when the gate reads UPTREND; everything else paper. Same logging. Mid-point check ~Dec 1, full review ~Jan 29. Judge returns on this test, not the 30-day one.

## 5. Lessons learned (add after every review — newest first)
- **10/29 · Check every holding's earnings date every day in the last week.** AMZN reported after the close on 10/29 while at a loss and 22¢ above its stop; it was flagged only that afternoon and gapped −7% through the stop. v2.16 now puts "SELL HALF BEFORE EARNINGS" in the ACTION line 7 days out.
- **10/29 · A stop inside the normal earnings swing gets hit before the report.** KNSA's stop was 4% away vs a ±7.7% expected move; it was shaken out the day before the report, then gapped +22%. Decide before the report: trim, hold, or accept it (v2.16 warning).
- **10/29 · Never pull a stop on a gap.** MRVL gapped through its stop on deal news; the stop sold at the open as planned. "Overreaction" is a guess — buy back only on a new setup.
- **10/29 · The gate rule exists for a reason.** The one real buy made in PRESSURE (MRVL) was the costliest loss of the test. v2.16 asks before any real buy outside UPTREND.
- **10/29 · One market drop can stop out several trades at once.** Four pullbacks stopped out on 10/22. Correlated positions are one bet; count themes and the market, not tickers.
- **10/29 · Vague sell words don't get followed.** "Tighten your stop" left the next step unclear. Every sell message now gives the price, the share count and where to change it.
- **10/22 · Check the data before believing a result.** 1 in 6 EODHD files had unadjusted splits, bad prints or spliced tickers. Repairing them erased most of Round 6's 'best' edge. Every new data source gets a jump audit first.
- **10/22 · Chart studies and Fibonacci don't pick stocks.** Across 21 years and ~1.5M signals, RSI, MACD, Bollinger, Ichimoku, Fibonacci and the rest did no better than a random stock bought the same day. Use the chart for trend, entry timing and the stop, not as a reason to buy.
- **10/22 · Free-data winners lie.** The free-data Round 6 winner lost to SPY on the EODHD data with delisted stocks, and free results moved ~4 pts/yr between two runs. Never act on a free-data result alone.
- **10/22 · Buying back a stock you sold usually doesn't pay.** Both buy-back versions (above the high since the sale; early 50-day reclaim) cost 1–3 pts/yr on 21 years of real data. After a stop-out, wait for a brand-new setup instead.
- **10/22 · Fewer, simpler rules won.** The best real-data combination is 4 plain rules: trend template, breakouts only, original stop, and S&P above its 200-day. Stacking more never helped in any round.
- **10/22 · Exits matter more than entries.** Two backtest rounds agree: the tight A2 trail sells winners too early; holding to the original stop (or a 50-day exit) earned far more per trade. Ask "when do I sell?" before "what do I buy?"
- **10/22 · More rules ≠ better.** Stacking regime + leadership + EPS/sales + sell signals (v3 package) did worse than any single change. Add one change at a time, and only what passes.
- **10/21 · When Finviz and Signal Desk disagree on EPS, check before trusting either.** ABNB passed Finviz "EPS Q/Q > 25%" while SEC data showed +4%. The AI write-up also called last quarter "Q3" before Q3 was reported (known quarter-label bug).
- **10/21 · Pre-earnings windows close fast.** OSCR and AVPT were 16 days from earnings: one day to break out before the 14-day rule blocked them. Check the window first; otherwise plan the post-earnings setup (§8).
- **10/21 · A BUY can still be a no.** NVDA rated BUY (pullback) while below a falling 50-day, with flat RS, in PRESSURE, and as a 3rd AI-infrastructure trade. The trend template would reject it. Log it as Paper and follow the Playbook, not the score.
- **10/17 · Leader rotation.** S&P −2% while equal-weight RSP +0.5%; last spring's top-100 stocks −5%, bottom-100 +4% (DELL, HPE −20%+, PLTR −11%). When SPY lags RSP and the strongest stocks fall hardest, treat it as a momentum-crash warning: no new real buys, keep stops, don't add to the hot theme.
- **10/17 · Theme beats sector.** MRVL (Technology) and PWR (Industrials) fell together on AI-capex worries. Check themes, not just sector labels (Fix #90).
- **10/16 · Sharp drops aren't pullbacks.** DDOG and PLTR rated BUY after −7% days because the pullback rule only checks distance to the 50-day. A −4%+ day or −10% over 5 days on heavy volume = selling, not an orderly pullback (v2.11 warning; Fix #31a–e).
- **10/15 · Deep "pullbacks" are corrections.** MRVL was 26% below its 1-year high when rated BUY. Cap pullback depth (~15–20%; Trend Template says ≤ 25%).
- **10/15 · Earnings timing can flip tomorrow's rescan.** PWR was 15 days from earnings — the 24-hour rescan would fall inside the 14-day rule. Check the date before planning a "buy tomorrow."
- **10/15 · Foreign filers aren't in SEC EPS data.** CVE (Canada) showed fundamentals "not checked"; verify from the company's release. Growth > 100% usually includes one-time items.
- **10/20 · SEC's data feed can lag a company's filing** (KNSA Q2 filed 7/28, missing from SEC data). When EPS shows "not available," read the 8-K press release.
- **10/13 · Most test trades came through the weakest entry** (pullbacks). Judge Signal Desk's breakout idea separately from the pullback rule.
- **Process:** logging bugs distort reviews (stale Entry Price leaked into 95 rows; fixed v2.10.1). Check the data before trusting conclusions.

## 6. What the great stock pickers agree on (and how Signal Desk uses it)
Distilled from O'Neil, Minervini, Darvas, Livermore, Weinstein, Lynch, Druckenmiller, Paul Tudor Jones, the Turtles/Seykota and Schwager's *Market Wizards* interviews. Their common ground is **risk control and discipline, not prediction**.

| Principle | Who | In Signal Desk today? | Next step |
|---|---|---|---|
| Cut every loss small and fast (7–8% max) | O'Neil, Minervini, PTJ | ✓ 8% stop, never lowered | — |
| Never average down; only add to winners (pyramid) | Livermore, Darvas, O'Neil | Partly (no averaging down by habit) | Test: add ½ position once a breakout is +3–5% with the stop at breakeven |
| Respect the market trend — most stocks follow it | O'Neil, PTJ (200-day rule), Druckenmiller | ✓ market gate | v3 regime sizing; **follow-through day** to re-enter after a correction (O'Neil) — not in the app |
| Buy leaders in **leading industry groups** | O'Neil, Minervini | ✗ (stock RS only) | Test an industry-group RS gate (top 40% of groups) |
| Buy at new highs / proper pivots, not cheap-looking stocks | Darvas, O'Neil, Minervini | ✓ breakout entry | — |
| Only take trades with reward ≥ 2–3× risk | Minervini, PTJ (5:1) | ✗ | Fix #32 reward-vs-risk check (e.g. target = next resistance or +20%) |
| Take some profit into strength; let the rest run | O'Neil (+20–25%), Minervini | ✓ SCALE_OUT at +20% | Test O'Neil's 8-week hold: a stock up 20%+ within 3 weeks of a breakout is held 8 weeks |
| Size by risk; cut size after losses, grow it after wins (progressive exposure) | Minervini, Turtles, Seykota | Partly (1% risk) | Test: after 3 losses in a row → half size until a win |
| Know what you own — the story in two minutes | Lynch | ✗ | Add a one-line "why this company is growing" to BUY results (AI or 10-Q) |
| Liquidity and the Fed drive the market | Druckenmiller | Logged only (market.json: credit spreads, VIX, yield curve) | Test as a regime input in November |
| Have a written method and follow it; review every trade | All of *Market Wizards* | ✓ rules + Decision Log + this playbook | Keep adding Lessons learned |

**Where they disagree — and Signal Desk's choice:** concentration (Druckenmiller, Minervini concentrate in their best ideas) vs diversification (Turtles). Signal Desk uses 1% risk per trade with ≤ 8 positions — closer to the disciplined middle. Re-test concentration only after the system proves an edge.

## 7. Sell playbook (for holdings — guidance now; candidates for the November backtest)
The hard rules stay: stop ≤ 8% below entry, never lowered; stop rule A2; SCALE_OUT at +20%. On top of those, watch for these warning signs (O'Neil, Minervini, Weinstein):

| Signal | What it looks like | Take |
|---|---|---|
| **Failed breakout** | Closes back below the pivot within a few days of breaking out, especially on volume | Biggest early warning. Cut or tighten to just under the breakout-day low |
| **Heavy-volume break of the 50-day** | First close below the 50-day on above-average volume after a run | Sell at least half; leaders often bounce off the 50-day, they rarely slice through it on volume |
| **Climax run** | Late in a long move: the biggest weekly gain of the run, several up days in a row, a gap up on huge volume | Take profit into strength — climax tops are where leaders peak |
| **Worst day of the move** | Largest one-day % drop since the breakout, on the heaviest volume | Treat as distribution; tighten stop or trim |
| **Distribution cluster** | 3+ down days on rising volume within ~2 weeks; footprints read flips to DISTRIBUTION | Tighten stop; no adding |
| **Stage change** (Weinstein) | 30-week (≈150-day) line flattens and price drops under it | Stage 3/4 — exit what's left |
| **Market turns** | Gate goes UPTREND → PRESSURE → CORRECTION | Tighten stops; no new real buys (v3 Layer 4) |

Process: decide the sell rule **before** the trade, write it in the Trades notes, and grade "did I follow it?" separately from "did it make money?"

## 8. Earnings playbook
Earnings are the biggest single-day risk for a holding. Gaps can jump straight past the stop.

**Before the report (holding):**

- Find the **expected move**: the options market's at-the-money straddle ÷ price (Barchart / broker "implied move"). Also look at the last 4 reports' moves.
- **Cushion test:** if the gain since entry > the expected move → OK to hold the full position. If the cushion is smaller → trim to half (or less) before the report. If the position is at a loss → don't hold a full position through it.
- Never add in the 14 days before a report (frozen rule).

**After the report:**

- **Gap up on heavy volume (≥ 2× normal) that holds the gap-day low** for 1–3 days = post-earnings drift setup, one of the better-documented edges (Bernard & Thomas 1989). Can add/buy on a hold of that low; stop under it.
- **Gap down through the stop** = sell at the open. No "waiting for a bounce."
- **Gap down but stop holds** = re-run Position Review after the close; a close below the 50-day on volume → sell (§7).
- Guidance matters more than the quarter: a beat with a guidance cut often fails.

Check every holding's next report date at each Position Review; the ACTION line flags it 7 days out (v2.16). FOMC next: Dec 8–9.

## 9. Setup library (exact definitions)
Pivot = the price the stock must close above to start a move (usually the top of the base/handle, + a few cents). Volume on the breakout ≥ 1.4× (frozen rule; O'Neil prefers ≥ 1.5×).

| Setup | Definition (O'Neil / Minervini) | Notes |
|---|---|---|
| **Cup with handle** | 7–65 weeks; cup 12–33% deep (up to ~50% in bad markets); handle in the upper half, drifts down ≤ 8–12% on light volume; pivot = handle high | The classic; a handle in the lower half or a "V" with no rest is weaker |
| **Flat base** | ≥ 5 weeks, ≤ 15% deep, usually after a prior breakout | Often a 2nd-stage base — good |
| **Volatility contraction (VCP)** | 2–4 pullbacks, each shallower (e.g. 25% → 12% → 6%), volume drying up on the last one; pivot = top of the last contraction | Footprints "volume dry-up" < 75% fits this |
| **High tight flag** | Up 100%+ in 4–8 weeks, then a 10–25% pullback over 3–5 weeks | Rare, powerful, volatile — size small |
| **Pullback to 50-day** | Orderly decline to the 50-day on lighter volume in an uptrend | Weakest evidence (§2, §5). Not after a −4% day / −10% week; not > 15–20% off the high |

**Base count:** count bases since the stock's last major low. **1st–2nd stage bases work best; 3rd–4th stage bases fail far more often** (the move is late, everyone owns it). A deep correction (> ~50%) resets the count. Note the base count on every BUY.
Extended = > 5% past the pivot → don't chase (frozen rule).

## 10. Market calendar check
Before a new real buy, check: **FOMC** decision days, **CPI**, the **jobs report** (usually the first Friday), and the stock's own earnings. These days bring large index moves; a breakout the day before can be undone the next morning. Not a rule — a "wait one day" nudge.
2026: FOMC Oct 27–28, Dec 8–9 (verify on federalreserve.gov). CPI and jobs dates: bls.gov release calendar.

## 11. Reading the institutional footprints panel (v2.12, info only)

| Signal | Evidence | How to read |
|---|---|---|
| Insider open-market **buys**, especially 2+ insiders ("cluster") | **Strong** — Lakonishok & Lee 2001; Cohen, Malloy & Pomorski 2012 | Real conviction: insiders sell for many reasons, buy for one. Sales are weak signals (often planned/routine) |
| **Estimate revisions** (rising analyst EPS estimates) | **Strong** — Chan, Jegadeesh & Lakonishok 1996 | Rising + price strength = good. Ignore anything flagged "suspect" (data change) |
| **Short interest** (days to cover ≥ 8) | **Moderate** — Asquith, Pathak & Ritter 2005 (high short interest predicts weak returns) | Pros betting against it. Also squeeze fuel — but don't buy *because* of a squeeze |
| **Up/down volume, accumulation/distribution days, pocket pivot, closing strength, dry-up** | **Practitioner** (O'Neil, Morales & Kacher) — little academic testing | Useful context; confirm a breakout, warn on a holding. Being tested in the day-30 review and November |

Overall read: ACCUMULATION / leaning / neutral / leaning distribution / DISTRIBUTION. Biggest weight: a DISTRIBUTION read on a holding = tighten stop (§7).

## 12. Mistake tally (tag every lesson in §5; fix the costliest first)

| Tag | Count | Examples |
|---|---|---|
| Deep or sharp "pullback" bought (really a correction / selling) | 3 | MRVL 10/15 (−26% from high), DDOG & PLTR 10/16 (−7% days) |
| Pullback entries stopped out (all paper) | 4 · **−4.0R / −$3,979** | ETON 10/19; FCX, MRVL, PWR all on 10/22 (market drop) → fixed: breakouts only (v2.16) |
| Theme crowding | 1 | MRVL + PWR 10/17 (AI capex) |
| Buying into a weak / rotating market | 2 · **−1.23R / −$1,221** | 10/17 leader rotation; MRVL real buy in PRESSURE 10/28 → fixed: gate guard (v2.16) |
| Earnings timing | 5 | PWR 10/15; OSCR & AVPT 10/21 (16 days out); KNSA shake-out before 10/27 (≈ −0.1R, missed +22%); AMZN gap through the stop 10/30 (cost to be logged) → fixed: 7-day earnings ACTION + shake-out warning (v2.16) |
| Missing / lagging data | 3 | CVE foreign filer 10/15; KNSA SEC lag 10/20; ABNB Finviz vs SEC EPS 10/21 |
| Logging bug | 1 | Entry Price leak (v2.10.1) |
| Chased extended | 0 | — |

At each review: add the money result per tag (from Trades/Outcomes) — the tag that cost the most gets the next fix. **Day-30 result:** pullback entries cost the most (−4.0R), then the gate break (−1.23R); both are fixed in v2.16.

## 13. Scorecard — Claude's calls (graded at each review)
Every straight take gets a row. Confidence = how sure (50% = coin flip, 80% = strong). Grade at 5 / 10 / 20 trading days vs SPY; "right" = the stock beat SPY for buy/hold calls, lagged it for pass/sell/trim calls. Goal: calls marked 70%+ should be right ~70%+ of the time. If not, I'm overconfident.

| Date | Ticker | Call | Conf. | Price | Why (short) | 5d | 10d | 20d |
|---|---|---|---|---|---|---|---|---|
| 10/20 | KNSA | Hold into 10/27 earnings, stop unchanged | 60% | $83.02 | RS +37, ACCUMULATION footprints, pocket pivot 10/19; Q2 EPS +30%, revenue +55% | ✅ +7.4 | ✅ +14.3 | ✅ +19.3 |
| 10/20 | OSCR | Watch — no buy before 11/5 earnings unless it breaks out 10/21 | 65% | $33.66 | Pivot $35.01; EPS swing may not repeat (next qtr est. loss); footprints mixed | ✅ -6.9 | ✅ -1.8 | ✅ -6.6 |
| 10/20 | AVPT | Pass (paper only on a 10/21 breakout) | 60% | $15.23 | EPS jump likely one-time; footprints lean distribution; short interest +13% | ❌ +8.0 | ❌ +9.9 | ❌ +8.4 |
| 10/20 | NRIX | Pass | 70% | $26.10 | No-man's land; biggest-volume day was a post-earnings DOWN day; 9.9 days to cover | ❌ +2.2 | ❌ +0.8 | ✅ -40.7 |
| 10/20 | ABNB | Pass | 65% | $176.94 | EPS +4% fails the rule; weakest setup (pullback); earnings in 16 days | ✅ -4.7 | ✅ -3.7 | ❌ +7.0 |
| 10/21 | KNSA | Hold full into earnings (cushion +9.8% > est. move 7.9%); stop $75.76 | 65% | $83.17 | Confirmed breakout 10/20 on 2.4× volume; ACCUMULATION; 0 sell warnings except market | ✅ +7.2 | ✅ +14.1 | ✅ +19.1 |
| 10/21 | NVDA | No real buy (paper only) | 65% | $216.47 | Below a falling 50-day, RS flat, PRESSURE, 3rd AI-infrastructure trade + concentration with existing holdings | ❌ +0.6 | ✅ -2.6 | ✅ -23.4 |
| 10/23 | KNSA | Trim half before 10/27 pre-market earnings (sell by Mon 10/26 close) unless price rebuilds the cushion | 70% | $79.00 | Cushion ≈ +4.3% vs thinkorswim market-maker move ±$6.11 (7.7%); stop $75.76 is only 4% away → a normal earnings gap down goes through it | ❌ +17.3 | ❌ +22.1 | ❌ +28.1 |
| 10/29 | MEDP | Watch — buy (paper while the gate isn't UPTREND) only on a close above $684.52 on ≥ 1.4× volume; pass on a close below ~$645 on volume | 60% | ~$674 | 1.5% under 52-week high, EPS +25% passes, earnings just out (no block); but revenue only +8.5%, 10/22 heavy-volume reversal off the high, market CORRECTION | ✅ -1.1 | ✅ -1.0 | ✅ -5.1 |
| 10/29 | MRVL | Keep the stop — let it sell at the open (gap down through the $228.30 stop on the Lumentum deal report); no pulling the stop | 60% | ~$223 pre-market | §8 rule: gap through the stop = sell at the open; deal size (~$80B vs $3.9B cash) means dilution/debt risk could get worse when terms come out; real buy made while the gate read PRESSURE (paper-only rule) | ✅ -35.4 | ✅ -24.7 | ✅ -31.6 |
| 10/29 | AMZN | Sell at least half before today's close (earnings after the bell); keep $243.58 stop on the rest | 70% | ~$243.80 | At a loss (−6%) going into earnings, $0.22 above the stop → a normal gap down fills well past it (§8: no full position through a report at a loss) | ❌ +11.5 | ❌ +11.3 | ❌ +9.6 |
| 10/29 | LLY ×2 | Hold through the earnings gap up; raise both stops to $1,287 (A2 +2R trail = high ~$1,408 − 3× ATR $40) | 70% | ~$1,374 | Earnings-day gap up = §8 hold; +2.2R reached; Kids account stop was still at $1,095 (never moved to breakeven) | ✅ +4.1 | ✅ +5.5 | ✅ +6.7 |
| 10/30 | BRZE | Pass — no buy even on a breakout above $45.95 | 70% | $45.80 | GAAP loss fails the EPS rule; 48% above the 50-day, RSI 84 after a 13× volume day; market PRESSURE | ❌ +4.7 | ❌ +3.4 | ❌ +6.9 |
| 11/06 | LLY (T4k) | Follow v2.16 ACTION: sell 4 of 8.465 shares at the Mon 11/9 open; stop on the rest to $1,333.20; run the same review on the Kids row | 60% | $1,354.00 | 3 warning signs: worst day of the move (−3.8% on 1.9× volume, 11/5), distribution cluster, market CORRECTION; +14.6% from entry banked on half; footprints still ACCUMULATION | ❌ +4.0 | ❌ +5.7 | ❌ +7.4 |
| 11/07 | BRK (core) | Hold — core rules: business story intact after Q3; sell only on a weekly close below a falling 200-day line or if the story breaks; keep at or under 10% of the account | 70% | Class A ~$878K | Operating EPS −5% but beat estimates; $9.6B buybacks then paused near prior highs (management sees fair value); $377B cash; watch Geico | ✅ +1.3 | ✅ +6.0 | ✅ +2.9 |
| 11/10 | SN | No buy (real or paper) while the gate reads CORRECTION; rescan when the gate turns UPTREND and buy only on a breakout BUY | 70% | — | App: score 80 but DON'T BUY (market CORRECTION hard gate); score has no proven edge (day-30: corr 0.06); the one real buy against the gate (MRVL) was the costliest loss | ✅ -0.5 | ❌ +5.2 | ❌ +13.3 |
| 11/11 | LLY (T4k, Kids) | Skip the optional +20% TAKE SOME PROFIT; hold the remaining shares, stop stays $1,333.20 | 65% | $1,437.85 | Already sold half 11/09; +20% scale-out is untested (Nov 23) and every trim tested so far lowered results (round8d); footprints ACCUMULATION, trend intact, RS +24.9 | ✅ +0.1 | ✅ +2.5 | ✅ +2.7 |
| 12/26 | AMD | Pass | 70% | $481.10 | Made in chat 12/26, logged late; the reason was not written down here | due 1/4 | due 1/11 | due 1/26 |

**Graded 1/2/2027 (17 calls; ✅ right, ❌ wrong; the number is the stock's return minus SPY's, in points):**

| Confidence | Calls | 5d | 10d | 20d |
|---|---|---|---|---|
| 60% | 5 | 3 | 3 | 3 |
| 65% | 5 | 4 | 5 | 4 |
| **70%** | 7 | **3** | **2** | **3** |
| All | 17 | 10 | 10 | 10 |

- **The 70% calls missed the goal:** right 43% / 29% / 43% of the time (5 / 10 / 20 days), worse than the 60% and 65% calls.
- **Holds:** 5 of 5 right at every window. **Pass, watch, trim or sell:** 5 of 12 at every window.
- **Small sample:** KNSA and LLY count three times each, over overlapping dates. Don't change a rule on this.
- **How graded:** logged price vs the close 5 / 10 / 20 trading days later, minus SPY, price only. The Watch rows (OSCR, MEDP) count as passes because neither triggered. MRVL "keep the stop, let it sell" counts as a sell. BRK (Class B) and SN start from the 11/6 and 11/10 closes.
- **BRZE was a buyout stock:** Salesforce had agreed to pay $47.50 a share in cash. The 10/30 "Why" cell missed that, so its grades mostly show SPY moving.
- **AMD (12/26)** is not counted yet: due 1/4, 1/11 and 1/26.

## 14. Open questions for the next reviews (mid-point ~Dec 1 · full review ~Jan 29)
- **Answered at day 30:** pullbacks vs breakouts (pullbacks → info only), UPTREND vs PRESSURE (gate kept, now guarded), the 100-point score (no predictive power → replace after Round 8), buy-back after a stop-out (no — Round 6).
- **AMENDMENT 11/11 (v2.16.3) — decided by Tony on the data:** SELL HALF on warning signs, the warning-sign stop raise and SELL HALF BEFORE EARNINGS are now **information only** (backtest `round8d-latest.md`: all three lowered R per trade in both periods, under both stops). The stop rule (A2), SELL ALL and the market gate are unchanged. From 11/11 the compliance scorecard is measured against v2.16.3. Earlier trims (LLY ×2, 11/09) were correct under the rules at the time.
- **The live test (Nov 2 → Jan 29) is an EXECUTION-DISCIPLINE test, not a profitability test** (agreed with the colleague 11/11). With ~12–25 trades a year and the edge in the top 5%, 60 days can't show an edge. A losing trade done by the rules = success; a profitable trade that broke the rules = failure. Compliance scorecard, from the Scans + Trades tabs: (1) valid signals taken — BUY scans while the gate read UPTREND that became a Real or Paper trade; (2) missed signals — such BUYs with no trade; (3) unauthorized entries — real buys that weren't a BUY or came outside UPTREND ("RULE BREAK"); (4) stop violations — a stop lowered, removed, or not honored after it was hit; (5) sizing violations — shares above "Shares (by risk)"; (6) manual overrides — any "My Call" against the app. Live stop rule = v2.16 (A2); the original stop is tracked as the shadow.
- **Three separate research tracks (never mixed):** (1) signal ranking — locked in `backtest/ranking-preregistration.md`, run after session 3; (2) portfolio capacity — 10 vs 15 vs 20 positions, same entry/exit rules, its own pre-registration; (3) execution discipline — the live-test scorecard above. Future inputs stay eligible only if they bring genuinely different information (fundamentals, estimate revisions, sector strength) and pass the same validation.
- **A2 trail vs original stop:** compare the shadow original stop on every closed trade.
- **Breakouts:** once the market turns UPTREND, do breakout BUYs beat the S&P over 10/20 days? Does 1.4× vs 1.5×+ volume matter (Fix #35)?
- **Footprints:** do ACCUMULATION vs DISTRIBUTION reads predict 5/10-day returns?
- **Earnings tools:** did the 7-day ACTION line and the shake-out warning prevent KNSA/AMZN-type losses?
- **Scorecard (§13):** hit rate by confidence level — are my 70% calls right ~70% of the time?
- **Round 8 (November, EODHD data saved offline):** all-US stocks; earnings-gap drift; momentum; 52-week vs latest-base pivots; Graham / Buffett / Lynch styles alone and with trend; Templeton (buying in corrections) and "green during the drop" leaders; strategy correlation (Dalio); sizing (Kelly / half-Kelly); report Sharpe, Sortino, Calmar and beta. **Footprint signals, one at a time before any combination** (up/down volume, accumulation/distribution days, closing strength, pocket pivot, volume dry-up, biggest-volume day — 5/10/20-day returns vs SPY, % profitable, worst drop; tune 2005–16, judge 2017–25); a colleague's suggested weights (A/D 30, up/down 20, close 15, biggest day 15, pocket pivot 10, dry-up 10) as one candidate vs equal and data-fit weights; a 21-day moving-average filter. Footprints are judged on **incremental** value: do they improve results among setups the existing rules already qualify, not just across all stocks? **Every result reports:** mean and median excess return vs SPY, confidence intervals and number of observations (overlap-adjusted for overlapping 5/10/20-day windows, and clustered by stock and by date, since repeat observations of the same stock and same-day market moves are not independent), and a split by market regime (bull, bear, sideways, high volatility). Then the data-driven score + odds panel, then the pattern-mining study.
- **Sizing:** what share of the money goes to the Signal Desk satellite vs a SPY core?

## 15. Where things are — any Claude session starts here
0. **Open `OPEN-ITEMS.md` first** (repo root) — the one to-do list. Chats don't remember each other: anything "for later" goes there before the chat ends, never only in a chat.
1. **Read §0** (how Signal Desk improves) and open **`backtest/rule-register.md`** — every rule's evidence, every test date, every open app fix. Update it the same day anything changes.
2. **App:** https://greendoormanagment-ux.github.io/signal-desk/ (one file, `index.html`; version in its title). Rules are fixed math; AI only writes commentary. `backtest/app-audit.md` shows the app and the backtest engine agree, and lists the known gaps. Re-run `scripts/backtest/tests/parity_app_vs_engine.py` after any change to the rating code.
3. **Tests:** lock a pre-registration file in `backtest/` on GitHub BEFORE running; code in `scripts/backtest/run_round8*.py`; results as `backtest/round8*-latest.md`. Build on 2005–16, check on 2017–25, **never touch 2026 data** (held back). Report results that show no effect.
4. **Data (private, never commit):** EODHD all-US daily files live on Tony's Mac (OneDrive "Signal Desk/Signal Desk Folder/eodhd"; licence = internal use). A cloud session must copy them over (≤ 40 MB per transfer), then `scripts/backtest/prep_universe.py` builds the pickle the round-8 scripts take. SEC earnings dates: `scripts/backtest/fetch_sec.py`.
5. **Uploading:** `git push` works from a Claude project thread once this repo is attached with push access (checked 1/2/2027). If it is blocked, edit files through the GitHub website in Chrome on Tony's Mac (he must be signed in), then verify with `git fetch` + compare.
6. **Decision Log:** Google Sheet "Signal_Desk_Decision_Log" (Scans, Trades, Outcomes, Fix List). Confirm the ticker in a row before editing it — rows shift. Keys and account values never go in this repo.
7. **Live test (Nov 2, 2026 → Jan 29, 2027):** an execution-discipline test on v2.16.x. Rules change only by a dated amendment Tony decides (§14). Display-only fixes are fine. Tony decides; the colleague advises.
8. **Calendar** (Tony's Green Door Management Google calendar): review Jan 29, 2027. Research reports since 11/21: `backtest/research-nov2026/` (start with `RESEARCH-ROADMAP.md`); mid-point check: `backtest/live-test-midpoint.md`.
9. **Talking to Tony:** plain words, short answers, straight takes, no repeated advisor disclaimers. Log every stock call in §13.

## 16. Mentors — how to think (the data still decides the rules)
- **Method:** Simons, Brown & Mercer — data over experts, small edges repeated · Patterson — clean data first, simple statistics done carefully · Card & Acemoğlu — always compare against a control group; separate cause from coincidence · Tao & Gowers — tell real structure from randomness; with enough data, fake patterns always appear · Scholze, Wiles & Perelman — don't trust a result until it's independently checked, even your own.
- **Rules:** Tao (compressed sensing) — a few rules that matter beat many that don't · Daubechies & Shiller — look at the data in the right form and time scale · Markowitz & Bogle — simple and low-cost beats complex; the index is the bar to beat.
- **Risk:** Munger — invert, avoid big mistakes first · Soros & Griffin — what matters is how much you lose when wrong; cut losers fast · Dalio — several bets that don't move together; every mistake becomes a better rule · Icahn's losses — follow what the market does, don't predict it; avoid leverage.
- **Styles to test (Round 8):** Graham (cheap and safe), Buffett & Munger (quality at a fair price), Lynch (growth at a fair price, PEG), Templeton (buy at maximum pessimism).
- **Character:** Wiles — persistence through failure · Perelman — truth over credit · Dalio — "I might be wrong."

_This file is public — never put account values, keys, or personal details here._
