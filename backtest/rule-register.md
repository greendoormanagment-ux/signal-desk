# Signal Desk — Rule Evidence Register

**Policy (Tony, 11/11/2026):** every instruction the app gives must have a pre-registered test behind it, or be shown as untested. New instructions are added here before they ship. Each test is locked on GitHub before it runs; results update this table.

**Open first:** `OPEN-ITEMS.md` (the one to-do list). **Review checklist:** every session and review (Nov 16, 23, 30 · Dec 1 · Jan 29) starts by opening this table. Any ⬜ row without a date gets one; nothing stays unscheduled. New fixes from reviews are added here the same day.

**Test counter (Playbook §0):** 16 strategy families tested 11/21–11/23 (report folder `backtest/research-nov2026/`). With this many tries, about one "pass" could be luck at the 5% bar — raise the bar as the count grows. Count: **21** (+4 SPY timing rules, 12/19; +1 half size in PRESSURE, 1/2/2027).

Status: ✅ supported by a test · ❌ test says it hurts (removed or to remove) · 🟡 tested, not proven · ⬜ untested · ⚪ no evidence either way / ≈ SPY · ℹ️ information only (no instruction)

## Buy side
| Rule (live v2.16.3) | Status | Evidence / next test |
| --- | --- | --- |
| Breakouts only (close above the 52-week pivot) | 🟡 | Round 8 s1: better in S&P, slightly worse outside; intervals overlap |
| Breakout volume ≥ 1.4× average | ✅ | `round8f-latest.md` (11/16): 1.2 / 1.4 / 1.6 / 2.0× tested — no challenger beats 1.4× in both periods; stays |
| Max 5% above the pivot | ✅ | `round8f-latest.md` (11/16): 3 / 5 / 8% tested — no challenger beats 5% in both periods; stays |
| Market gate: no buys in CORRECTION | ✅ | `research-nov2026/gate/gate-latest.md` (11/22): with no gate, returns fall 4–5 pts a year and drawdowns deepen — the gate earns its place |
| Market gate DEFINITION (SPY + QQQ vs their 50-day lines, 5+ distribution days in 25 sessions, 5% expiry, both indexes must agree) | ✅ | `research-nov2026/gate/gate-latest.md` (11/22): beat stricter, no-gate, SPY 200-day and SPY 21-day versions; buying resumes ~9 days after a low, and idle money in SPY rides the rebound. "Bottom leaders" after a crash ❌ (they lagged) |
| Real money only in UPTREND (PRESSURE = paper only) | 🟡 | `round8e-latest.md` (11/11): UPTREND-only had the higher return in all 4 comparisons (+0.7 to +4.1 pts/yr); drawdowns mixed → inconclusive by the pre-registered bar; rule stays |
| Half size (0.5% risk) in PRESSURE | 🟡 | `round8g-latest.md` (1/2/2027): inconclusive by the pre-registered bar → UPTREND-only stays. Live stop +0.2 / +0.5 pts/yr (bar was +1.0), drawdown 9 pts deeper in 2005–16; original stop −0.1 / −3.7 pts/yr. PRESSURE trades crowd out better UPTREND ones |
| EPS growth ≥ 25% (hard block) | 🟡 | `round8f-latest.md` (11/16): pass and fail trades earn the same R. Quality tests (11/22): EPS growth as an ingredient −0.17%/month, no edge → **Jan 29**: information only |
| No buys within 14 days of earnings | 🟡 | `round8f-latest.md` (11/16): no difference inside vs outside the window (7 / 14 / 21 days) → next version: candidate for information only |
| 24-hour rule (rescan tomorrow, then buy) | 🟡 / ❌ | `round8f-latest.md` (11/16): same R per trade, lower portfolio return in all 4 comparisons; HURTS with the original stop → next version: optional, drop if the original stop is adopted |
| Sector / theme crowding ("consider skipping") | ⬜ | needs sector history for the backtest universe (none yet; `sectors.json` is today's labels only) → **Jan 29**: decide whether to buy sector data or label it untested |
| 100-point score | ❌ | day-30 corr 0.06; `research-nov2026/ranking/ranking-latest.md` (11/21): no better than random (46th percentile of 2,000 random orders) |
| Footprints, trend filters (21-day, momentum, drift) | ℹ️ | Round 8 s2/2b: none adds value — information only |

## Sell side
| Rule | Status | Evidence / next test |
| --- | --- | --- |
| Stop rule A2 (trail) | ❌ vs original | Round 8 s1: the original stop beats A2 in every universe, period and regime → next version |
| Sell half on warning signs · warning stop-raise · sell half before earnings | ❌ | round8d: all lower R per trade → info only since v2.16.3 |
| SELL ALL when the stop is hit | ✅ | core of every backtest |
| 7.5% loss rule | ⚪ no evidence | `research-nov2026/sellrules/sellrules-latest.md` (11/22): redundant with the original stop (+0.006R) → **Jan 29**: candidate to remove |
| Stage 4 exit (price < 200-day and 50-day < 200-day) | 🟡 keep | `research-nov2026/sellrules/sellrules-latest.md` (11/22): per trade not proven, but without it the portfolio collapses (10-slot CAGR 6.9% → 0.3% / 9.5% → 4.6%) |
| Take some profit at +20% (optional) | ❌ | `research-nov2026/sellrules/sellrules-latest.md` (11/22): selling half −0.2 to −0.3R, selling all −0.4 to −0.6R, both periods → **Jan 29**: remove the prompt |
| Holdings tab: Stage 4 → cut half or more (core holdings) | ⚪ no evidence | `research-nov2026/sellrules/sellrules-latest.md` (11/22): no lag in 2005–16, −1.8% vs SPY over 6 months in 2017–25 → caution, not a rule |

## Portfolio
| Rule | Status | Evidence / next test |
| --- | --- | --- |
| 10 positions, 1% risk each, max 20% per position | 🟡 | `research-nov2026/`: 20–30 smaller positions steadier than 10 (earnings-gap and package tests); volatility sizing and gap cushion ❌ (`research-nov2026/sizing/sizing-latest.md`, 11/22) → **Jan 29** |
| Which signals get the slots (current: score order) | ❌ current · 🟡 M1 | `research-nov2026/ranking/ranking-latest.md` (11/21): current order = random; simple composite M1 +4 pts/yr in 2017–25 but failed 2 of 5 rules → hypothesis, check on new data |

## Whole-system challengers (same data, same bar)
| Challenger | Status | When |
| --- | --- | --- |
| SPY buy-and-hold (the bar to beat) | in every report | S&P version ≈ SPY; all-US trails it (Round 8 s1) |
| Pure momentum ranking (strongest stocks, rebalanced monthly) | ❌ | `research-nov2026/momentum/momentum-latest.md` (11/21): far behind SPY in both periods |
| SPY timing (10-month avg, 200-day avg, absolute momentum, Signal Desk gate on SPY) | ❌ | `spy-timing-latest.md` (12/19): crashes much smaller (2008: −4% to −35% vs −55%) but 2–7 pts a year less return in 2017–25 → keep idle money in SPY |
| Core SPY + Signal Desk satellite | ⚪ ≈ SPY | `research-nov2026/coresat/coresat-latest.md` (11/22): every mix ≈ 100% SPY — safe, not better |
| Next-version package re-tested as one system | ⚪ ≈ SPY | `research-nov2026/package/package-latest.md` (11/22): breakouts + earnings gaps ≈ SPY; breakouts dilute the gaps. 2026 holdout (earnings gaps, 20 positions) ❌ trailed SPY with 2.5× the drawdown (`research-nov2026/holdout2026/holdout2026-latest.md`) — 2026 data now used |

## New ideas to test (added 11/14 — each locked before it runs)
| Idea | Status | When |
| --- | --- | --- |
| Position size by volatility (calmer stocks get more, wild ones less) vs equal dollar risk | ❌ | `research-nov2026/sizing/sizing-latest.md` (11/22): no gain |
| Add to winners (a second piece once a trade is up 1R or 2R) vs one entry | ⬜ | needs a multi-lot portfolio engine → research queue #7 (`OPEN-ITEMS.md`) |
| Re-entry after a stop-out (buy back on a new high) on all-US data | 🟡 | `research-nov2026/sizing/sizing-latest.md` (11/22): +5 to +7 pts/yr in 2017–25 but worse in 2005–16 → track live (info only) |
| Sector strength as a ranking input (breakouts in leading sectors first) | ⬜ | no sector history for the universe → **Jan 29** with the sector-data decision |
| Earnings gap as its own entry setup (not a filter on breakouts) | 🟡 | strongest per trade (+1R, incl. delisted) but EG30 ≈ SPY +0.5–1.3 pts, not proven; 2026 holdout ❌ (`research-nov2026/earngap-full/earngap-full-latest.md`, `research-nov2026/holdout2026/holdout2026-latest.md`) → track live, info only |
| Stricter pullback entry vs breakouts only | ❌ | `research-nov2026/pullback/pullback-latest.md` (11/22): only "volume dries up" helps per trade; adding strict pullbacks lowers returns → pullbacks stay information only |
| More chart indicators layered on breakouts | ❌ stop | nine failed for the same reason (Round 8 s2/2b) |
| Quality / value styles (Buffett, Lynch, Graham, alone and + trend) | ❌ | `research-nov2026/quality/quality-latest.md` (11/22): none beats SPY reliably; Buffett + trend closest (+1.2–1.6 pts, not proven); low P/E the most consistent ingredient |
| Gap-ups on any news (price-only) | ❌ portfolio · ✅ per trade | `research-nov2026/gap/gap-latest.md` (11/21): +0.5 to +0.95R per trade, portfolio trails SPY |
| **Stale watchlist** (found 11/18): the scan list only changes when Tony adds or removes a name, so it ages — new leaders never come in, faded ones never leave. Challenger: a list refreshed by rules (in: Stage 2 above a rising 200-day + RS top 20% + within 25% of the 52-week high + EPS ≥ 25%; out: two weekly closes failing, kept on a "Dropped" list and still tracked) vs today's fixed list. Same as the v3 "leader shortlist". Not changed during the live test (it would change what the test scans) | ⬜ | → **Jan 29** review: backtest the in/out rules on the EODHD data first |
| **Outside sources: IBD 50 and Finviz presets** (Tony, 11/18: "not sure their suggestions have merit"). Does a stock from IBD 50 or a Finviz preset do better than our watchlist and SPY? Finviz presets are rules → can be backtested on 2003–2026 data; IBD 50 has no history → forward-test only (record the list each week, track 5/10/20-day returns vs SPY) | ⬜ | Finviz → backtest with the **Jan 29** list work · IBD 50 → only if Tony starts recording it |

## App fixes (not rules — next version)
| Fix | Found | Status |
| --- | --- | --- |
| Watchlist results board (all scanned stocks in one table, best on top) | 11/09 | next version |
| Tap to reopen any scan without rescanning | 11/09 | next version |
| Don't repeat SELL HALF after a partial sale is logged | 11/09 | moot since v2.16.3 (no SELL HALF instruction) |
| Refresh row numbers after I SOLD SOME splits a row | 11/09 | ✅ done (v2.16.5) |
| Top verdict vs ACTION box wording conflict (HOLD vs action) | 11/07 | next version |
| "Check operating EPS" warning when official EPS fails | 11/07 | dropped — operating income separates trades no better than official EPS (`round8f-latest.md`) |
| Watchlist PAUSE / auto-pause | 11/10 | ✅ done (v2.16.1) |
| One-tap + WATCHLIST | 11/10 | ✅ done (v2.16.2) |
| WHAT TO DO NOW says "take partial profits" without "optional" (ACTION box says optional) — make them match | 11/11 | ✅ done (v2.16.5) |
| App doesn’t know a position was already trimmed (SCALE_OUT keeps prompting) — fix: sheet script returns any closed row with the same ticker + account + entry date (date, shares, reason); app shows “already took profit on [date], the rest rides with the stop” | 11/11 | next version (display only) |
| Earnings dates not yet announced show as unknown (Alpha Vantage lists only announced dates; ~850 companies between seasons) — fill the gap with an estimate from SEC history (last year’s same-quarter 8-K date), labeled “estimated” | 11/14 | next version |
| Nightly data check failed 9 nights (11/6–11/14) on a seasonal earnings-count threshold — data was saved every night | 11/14 | ✅ fixed (threshold 300) |
| App vs backtest parity check (`scripts/backtest/tests/parity_app_vs_engine.py`, results in `app-audit.md`) | 11/14 | ✅ done — price rules and market gate identical on 4,429 stock-days |
| Row numbers refresh after I SOLD SOME · +20% prompt says "optional" everywhere | 11/14 | ✅ done (v2.16.5) |
| Position sizing: fixed $ risk, no per-position cap, no position-count limit (backtest: 1% of account, 20% cap, 10 positions) | 11/14 | next version, after the Nov 30 portfolio test |
| Eligibility check in the app (≥ $5 and ≥ $20M/day, as in the backtests) | 11/14 | next version |
| AI adjusted EPS overrides official SEC EPS in the 25% rule (backtests used SEC only) | 11/14 | cannot be backtested (no history) — moot if the EPS rule becomes information only |
