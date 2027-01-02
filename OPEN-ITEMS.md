# Signal Desk — open items (the one to-do list)

**Why this file exists (Tony, 12/2):** chats don't remember each other, and items were getting lost (the Nov 21 Fix List text, the unuploaded test results). From now on, anything "to do later" goes here **before the chat ends** — not only in a chat or a calendar note.

**Rules for every Claude session:** (1) open this file first, then `PLAYBOOK.md` §15 and `backtest/rule-register.md`; (2) at the end of the session, update this file: tick what's done, add anything new with a date; (3) if this file can't be uploaded (Mac off, GitHub signed out), say so plainly and put the update on the calendar.

_Last updated: 2027-01-02._

## Waiting on Tony
| Item | Since | Notes |
| --- | --- | --- |
| Decide: make the repo private? | 11/21 | Free GitHub Pages doesn't serve private repos → the app would go offline. Options: GitHub Pro ($4/mo), or move the app to Netlify (free, private repo OK; the beta plan uses Netlify anyway). Thinking it over. |
| Use stop-market (stop loss) orders, not stop-limit | 11/20 | Fidelity's stop-limit didn't fill on LLY. Check every open stop order's type and share count. |

## Claude — next sessions
| Item | When |
| --- | --- |
| Research #2–7 in order: low-volatility stocks · short-term mean reversion · 60-day earnings drift · regime study · pattern-mining · adding to winners (see `backtest/research-nov2026/RESEARCH-ROADMAP.md`) | next: #2 low-volatility stocks |
| "What's Working" stops at Scans row 1000 (Oct 29), so none of the 1,126 entry scans since Nov 2 (the live test) are counted. `buildWhatsWorking` has `N = 1000`. Decide how to add them (found 1/2; about 1,300 more rows of Google price lookups, so check the sheet doesn't slow down) | before **Jan 29** |
| Run the half-size in PRESSURE test (rules locked 1/2: `backtest/pressure-half-size-preregistration.md`; test 21). Needs the EODHD data on Tony's Mac | before **Jan 29** |
| Grade the AMD 12/26 call in Playbook §13 | 1/4, 1/11, 1/26 |
| Keep the test counter in the rule register; raise the bar as it grows | every test |
| Upload the Nov 21–23 test scripts (`run_*.py`) to the repo, without the contact e-mail | when convenient |

## Decide at the Jan 29, 2027 review (next version)
1. Stop rule: switch A2 trail → **original stop** (Round 8 s1; mid-point shadow check in `backtest/live-test-midpoint.md`).
2. Remove: 24-hour rule · +20% "take some profit" prompt (hurts) · 7.5% loss rule (redundant). Keep the Stage 4 exit.
3. EPS ≥ 25% and the 14-day earnings block: not proven → information only or ranking inputs.
4. Breakouts' role: the weakest part of the system → watchlist / information, or keep with smaller positions? Earnings gaps: strongest per trade but failed the 2026 holdout → track live, info only.
5. Sizing in the app to match the backtests (1% risk, 20% cap, position count); eligibility ≥ $5 and ≥ $20M/day.
6. Watchlist going stale; IBD 50 / Finviz picks test.
7. Nightly scanner: decide what it scans for after items 1–4 (a breakout-only scanner would automate the weak link).
8. App fixes in the register's "App fixes" table (results board, tap to reopen, already-trimmed detection, estimated earnings dates, ACTION wording).
9. Then: build → new live test → 3-person private beta (Netlify, keys server-side).

## Done (recent)
- 1/2: "What's Working" averages fixed in the sheet script and rebuilt: shows medians, and skips split price errors (any 5/10/20-day move over +100% or under -75%). Skipped: RELI, and SNDK (8-for-1 split, showed a false -87%). Reporting only.
- 1/2: app v2.16.7 uploaded (display only: pullbacks more than 5% below the pivot no longer say "Near pivot") · 17 scorecard calls graded in Playbook §13 (10 of 17 right at each window; the 70% calls were right only 43% / 29% / 43%) · half-size PRESSURE rules locked.
- 12/02: mid-point check (`backtest/live-test-midpoint.md`) · this file created.
- 12/19: research #1 SPY timing — ❌ all four rules cut crashes but lose 2–7 pts a year (`backtest/spy-timing-latest.md`); counter 20. TGT paper trade closed at the stop (+0.83R).
- 12/16: Nov 21–23 reports, mid-point check and this file uploaded to GitHub (`backtest/research-nov2026/`). The 12/2 rule register + Playbook edits were redone and uploaded 12/19.
- Fix List statuses F27, F70, F72, F80, F97: already filled in the sheet (checked 12/2).
- 11/20: LLY closed in both accounts by the stop (+1.70R / +2.11R on the second halves).
