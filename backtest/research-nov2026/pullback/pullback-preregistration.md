# Stricter pullbacks (Fix List #80–84) — pre-registration (locked 2026-11-22, before any run)

Pullbacks have been information only since v2.16 (all 12 day-30 trades were pullbacks; Gate 2 found no edge). Fix List #86 set
the roll-out rule: test each stricter rule alone, keep only those that help on years not used for picking them. Playbook §0:
development 2005–16 (pick rules), validation 2017–25 (judge once). 2026 not used. EODHD all-US incl. delisted, Round 8 costs.

## Base pullback (PB0)
Engine pullback signal (close within −3% / +3% of the 50-day, above the 200-day, live gate not CORRECTION, eligibility $5 / $20M),
pullback stop (50-day −7%, never more than 8% below the buy), exits = original stop + Stage 4 (current best), no 7.5% rule, no profit taking.

## The five stricter rules (exact)
| # | Rule — the pullback BUY counts only if… |
| --- | --- |
| R80 orderly | no day in the last 5 sessions closed ≤ −4% or fell more than 2 × ATR, and the 5-day change is ≥ −10% |
| R81 volume dries up | average volume of the last 5 sessions ≤ 0.8 × the 50-day average |
| R82 rising 50-day | the 50-day average today is above its value 10 sessions ago |
| R83 drop has stopped | the signal day closes above the prior day's high |
| R84 depth cap | the close is within 20% of the 252-day high |

## Step 1 — which rules help? (2005–16 ONLY)
For each rule separately, among PB0 trades: mean R of trades the rule KEEPS minus mean R of trades it REMOVES, two-way clustered
(stock, month) 95% interval. **Rule kept** if the difference is > 0 with the interval above zero.

## Step 2 — strict pullback (PBS) = PB0 + all kept rules (no tuning). If none kept → no PBS; result reported.

## Step 3 — judge once (2017–25)
Does adding PBS to the current best version help? B0 = breakouts + earnings gaps (20 positions, 0.5% risk, current gate, idle SPY;
earnings gaps first, then the rest in random order). B0+PBS = same with PBS trades added. Median of 50 random orders.
**Adopt** only if: B0+PBS CAGR higher than B0 in both periods · drawdown no more than 3 pts worse in both periods · validation
block bootstrap of (B0+PBS − B0) ≥ 95% above zero (single candidate, p < 0.05). Also reported: PBS alone vs SPY, mean R of PBS
trades vs breakouts in validation, and the scorecard. Live app unchanged (frozen to Jan 29, 2027).
