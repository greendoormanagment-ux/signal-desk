# Signal Desk — research roadmap and where things stand (written 2026-11-23)

Start here in any new session, together with PLAYBOOK.md §0/§15 and backtest/rule-register.md in GitHub.
All reports referenced below are in OneDrive "Signal Desk/Signal Desk Folder/backtest-results/<folder>".

## Principles (agreed 11/23)
1. **SPY is always the bar** — not "better than the last O'Neil version".
2. O'Neil / Minervini were only a starting point. Test **whole different strategy families**, not just tweaks.
3. Data leads: rules locked before every run, development years to choose, validation years to judge, 2026 now used up
   (future confirmation = live trading only).
4. **Test counter:** every family tested adds to the count; with ~15 families run, about one "pass" could be luck at the 5% bar.
   Raise the bar as the count grows. Count so far (11/21–11/23): 16.
5. Claude brings its own ideas, honestly.
6. Every report shows the 3-number scorecard: gap to SPY · average R per trade · worst drop.

## What the tests found (11/21–11/23)
| Folder | Test | Result |
| --- | --- | --- |
| momentum | Momentum ranking | ❌ far behind SPY |
| gap | Gap-ups (any news) | ❌ portfolio; real per-trade edge |
| earngap, earngap-full | Earnings-day gaps (incl. delisted) | 🟡 ≈ SPY +0.5–1.3 pts, not proven |
| ranking | Ranking signals | ❌ current score = random; M1 composite close |
| sellrules | Sell rules alone | ✅ keep Stage 4 · ❌ +20% profit-taking hurts · 7.5% rule redundant |
| package | Breakouts + earnings gaps | ≈ SPY (tie) |
| holdout2026 | Earnings gaps on sealed 2026 | ❌ trailed SPY, deeper drop |
| coresat | Core SPY + satellite | ≈ SPY |
| gate | Market gate variants / bottom leaders | ✅ keep current gate · ❌ bottom leaders lag |
| sizing | Vol sizing, gap cushion, re-entry | ❌ none adopted · re-entry strong 2017–25 only (track live) |
| quality | Buffett / Lynch / Graham + ingredients | ❌ none; Buffett + trend closest; split bug found and fixed |
| pullback | Stricter pullbacks #80–84 | ❌ hurt; only "volume dries up" helps |

**Best version now:** breakouts + earnings gaps, original stop + Stage 4, current gate, 20 positions, idle SPY →
7.3% vs SPY 7.5% (2005–16), 13.5% vs 14.9% (2017–25). A tie within ±3 pts of order luck.

## Next research, in order (Claude's recommendation)
1. **Trend-following on SPY itself** (10-month / 200-day rule) and **dual momentum** (US stocks vs international vs bonds) —
   goal: SPY-like return with much smaller crashes. Uses the ETFs already in the data. Quick.
2. **Low-volatility stocks** (calmest 20–50 liquid stocks, monthly) vs SPY.
3. **Short-term mean reversion** (strong stocks after a sharp 3–5-day drop, hold a few days) — the opposite of breakouts.
4. **Earnings drift, done properly** — simple ~60-day hold after an earnings-day gap instead of breakout exits.
5. **"Which approach works in which market"** — regime study (re-entry, deep pullbacks and beaten-down stocks worked in
   2017–25 / at bottoms, not in 2005–16).
6. **Pattern-mining study** (what happens BEFORE big moves; plan saved Oct 24) — the most data-led idea.
7. Adding to winners (needs a new multi-lot portfolio engine).
8. Sector tests need sector labels (no data yet). IBD / Finviz picks test (needs their historical lists).

## Housekeeping still open
- Upload backtest-results to GitHub; update rule register (incl. the test counter) and Playbook. Make the repo private.
- Dec 1 mid-point check · Jan 29, 2027 full review → decide the next version → build → live test → 3-person beta.
