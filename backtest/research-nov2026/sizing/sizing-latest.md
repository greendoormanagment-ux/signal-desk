# Sizing + re-entry batch — results (run 2026-11-22)

Pre-registered in `sizing-preregistration.md` (saved to OneDrive before the run). Base B0 = current best version (breakouts +
earnings gaps, original stop + Stage 4, current gate, 20 positions, idle SPY). Day-by-day median of 50 random orders.

## Verdict: ❌ nothing adopted — but re-entry is worth watching

| | 2005–16 CAGR | Max DD | 2017–25 CAGR | Max DD | Avg R dev / val | Trades dev / val | Bootstrap vs B0 | Holm p |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SPY | 7.5% | −55.2% | 14.9% | −33.7% | | | | |
| **B0 base** | **7.28%** | −57.0% | **13.45%** | −34.6% | 0.92 / 0.67 | 9,605 / 10,002 | – | – |
| V1 volatility sizing | 7.33% | −54.4% | 12.19% | −34.2% | same trades | | 12% | 1.0 |
| V2 gap cushion (#33) | 6.20% | −55.4% | 13.26% | −35.1% | same trades | | 30% | 1.0 |
| V3 re-entry (standard) | 5.97% | −58.5% | **18.37%** | −35.6% | 0.84 / 0.61 | 12,046 / 12,497 | 81% | 0.57 |
| V4 re-entry (early) | 7.03% | −58.1% | **20.29%** | −34.8% | 0.81 / 0.61 | 12,244 / 12,635 | 91% | 0.36 |

- **Volatility sizing (V1):** slightly smaller 2005–16 drawdown, but lower 2017–25 return. No gain.
- **Gap cushion (#33, V2):** costs about 1 pt a year in 2005–16, nothing gained after. The app's info-only "gap risk $" line is
  enough; don't shrink positions for it.
- **Re-entry after a sale (V3, V4):** a big lift in 2017–25 (+5 to +7 pts a year over B0, and above SPY's 14.9%) but **worse
  in 2005–16**. Fails "better in both periods" and the Holm test. The 2017–25 market rewarded buying strong stocks back; the
  2005–16 market did not. Round 6 decided "no buy-back after a stop-out" — this run doesn't overturn that, but it is the most
  promising open lead: a candidate to track live (log every re-entry signal, info only) rather than adopt.

Not tested tonight: adding to winners (needs a new portfolio engine). Still open.
Live app unchanged (frozen to Jan 29, 2027).
