# Sizing + re-entry batch — pre-registration (locked 2026-11-22, before any run)

Open rule-register / Fix List items: position size by volatility · #33 gap cushion in sizing · re-entry after a stop-out
(all-US data). Playbook §0: development 2005–16, validation 2017–25. 2026 not used.

## Base (B0) — the current best version
Breakouts + earnings-day gaps, original stop + Stage 4 exit, no 7.5% rule, no profit taking, current market gate (G0),
20 positions, 0.5% risk, max 10% per position, idle SPY, earnings gaps first, Round 8 costs, all-US incl. delisted.
Median (day-by-day) of 50 random same-day orders.

## Variants (one change each)
| ID | Change |
| --- | --- |
| V1 | **Volatility sizing:** risk per trade × (median ATR% of all signals ÷ this stock's ATR% at the signal), capped 0.5×–1.5× |
| V2 | **Gap cushion (#33):** size as if the loss per share were (entry − stop) + 1 × ATR → fewer shares on jumpy stocks |
| V3 | **Re-entry (standard):** after a sale, buy back if the stock closes above its high since the sale (engine `reentry=True`) |
| V4 | **Re-entry (early):** buy back on a 50-day reclaim + 10-day high (engine `reentry="early"`) |
Not built tonight: adding to winners (needs a new portfolio engine) — stays open.

## Adopt a variant over B0 only if (all)
CAGR higher than B0 in both periods · max drawdown no more than 3 pts worse in both periods · validation monthly block bootstrap of
(variant − B0) ≥ 80% above zero with Holm p < 0.05 across the 4 variants. Scorecard reported for each.
Live app unchanged (frozen to Jan 29, 2027).
