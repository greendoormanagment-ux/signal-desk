# Half size in PRESSURE — pre-registration (LOCK by committing to GitHub before any result is run)

_Drafted 2026-12-21. Locked when this file is committed to `backtest/` on main. Test counter: this is test **21**._

**Question.** The live rule allows real-money buys only when the market gate reads UPTREND (PRESSURE = paper only). Round 8e (11/11) compared full size in PRESSURE against no buys in PRESSURE. UPTREND-only won all four comparisons, but PRESSURE breakouts were still profitable on average with the original stop. The verdict was inconclusive. **Half size in PRESSURE was never tested.** Does it beat UPTREND-only?

**Champion vs challenger (one change only).**

| Variant | UPTREND | PRESSURE | CORRECTION |
| --- | --- | --- | --- |
| G1 — champion (live rule) | buy, 1% risk | no buy | no buy |
| G2 — challenger | buy, 1% risk | buy, **0.5% risk** | no buy |

- The gate is read at the **signal-day close**, the same reading the app shows. A position keeps its entry size even if the gate changes later.
- A half-size position takes one slot, the same as a full-size one. This is deliberate: round 8e found that PRESSURE trades crowd out better UPTREND trades.

**Setup (same as round 8e, nothing re-tuned).** Breakouts only. All US stocks, delisted included. Point-in-time eligibility. Costs 0.07%/side plus liquidity slippage. 10 slots. Idle money in SPY. **Median of 10 random same-day orders.** Development 2005–16 decides; validation 2017–25 checks. The 2026 data stays sealed.

**Stops.** Primary = A2 trail (the live rule). Secondary = original stop, because it is the leading candidate for the Jan 29 version. Both are reported. The verdict needs both.

**Measured.** Portfolio CAGR, excess vs SPY, max drawdown, Sharpe, Calmar. Trade level: mean R of PRESSURE-entry trades vs UPTREND-entry trades (two-way clustered by stock × entry month, 95% interval). Also how often a PRESSURE position held a slot on a day an UPTREND breakout was skipped for lack of room. Regime split: bull, bear, sideways, high volatility.

**Verdict (decided on development, checked on validation, under BOTH stops):**
- **ADOPT G2** only if all three hold:
  1. G2's CAGR is at least **+1.0 pt/yr** higher than G1's in **both** periods. The bar is raised from round 8e's because the test count is now 21.
  2. G2's max drawdown is no more than **2 pts deeper** than G1's in both periods.
  3. PRESSURE-entry trades have a positive mean R, with the 95% clustered interval above 0 in development and a positive mean in validation.
- **KEEP G1** if G1's CAGR is equal or higher in both periods.
- **INCONCLUSIVE** otherwise → G1 stays (it is the more cautious rule), marked 🟡 in the rule register.

No changes after results are run. A result showing no effect is reported, not dropped. An ADOPT verdict changes nothing live by itself. It goes to the **Jan 29, 2027 review** as a candidate for the next version, then is re-tested with the rest of the new package (Playbook §0: "rules interact"). It goes live only by Tony's dated decision.

**Rule-register row to add when locked:**
`| Half size (0.5% risk) in PRESSURE | ⬜ | pressure-half-size-preregistration.md (locked 12/__) → run before Jan 29 |`
