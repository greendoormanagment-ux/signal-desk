# 2026 holdout check — earnings gaps only, 20 positions (locked 2026-11-22, before 2026 is used)

The sealed 2026 data (EODHD, 2026-01-02 → 2026-10-23, 204 sessions) has not been used for any decision in any round.
This is its first and only use for this rule. No rule, setting or parameter changes after this run.

## Why this candidate
`package-latest.md` (11/22): earnings gaps alone with 20 positions beat SPY in both 2005–16 and 2017–25 (+2.7 / +2.3 pts a
year), but 20 positions was chosen after seeing those numbers. The pre-registered earnings-gap test (11/21: 10 and 30
positions) narrowly failed on statistics. 2026 is the clean, unseen check.

## The system (fixed — identical to the package context run)
Earnings-day gaps only: earnings filing (SEC 8-K Item 2.02) that day or the session before · open ≥ 4% above the prior close ·
volume ≥ 2× 50-day average · close in the upper half of the day's range · close above 50- and 200-day · live market gate not
CORRECTION/UNKNOWN · price ≥ $5 · 50-day dollar volume ≥ $20M. Stop = max(gap-day low, close × 0.92), never moved.
Exit: stop or Stage 4 (close < 200-day and 50-day < 200-day → next open). No 7.5% rule, no profit taking.
Portfolio: **20 positions, 0.5% risk, max 10% per position**, idle money in SPY, Round 8 costs, median of 10 random
same-day orders. Entries from 2026-01-02; open positions marked to market on 2026-10-23.

## Pass (both must hold)
1. Portfolio total return 2026-01-02 → 2026-10-23 beats SPY's total return over the same days.
2. Max drawdown no worse than SPY's + 5 points.
Also reported: return at 0.20%/side costs, number of trades, mean R of closed trades, results at 10 and 30 positions (context).

## What a result will mean (stated in advance)
- 204 sessions is short. A **pass** is supporting evidence — enough to make earnings gaps the lead candidate for the Jan 29
  review and the live test — not proof. A **fail** means the edge did not show up in fresh data, and earnings gaps stay a
  hypothesis, not the next version's core.
- Either way, the live test (from Jan 2027) is the next confirmation.
