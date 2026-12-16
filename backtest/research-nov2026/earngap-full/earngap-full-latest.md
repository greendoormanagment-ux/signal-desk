# Earnings-gap re-test WITH delisted companies — results (run 2026-11-21)

Pre-registered in `earngap-full-preregistration.md` (locked before the new dates arrived). Same rules, portfolios,
periods and pass bar as `earngap-latest.md`; only the earnings-date coverage changed.

## Coverage
Second SEC run (`fetch_earn_dates_delisted.py`, name match → SEC company ID, checked against filing activity while the
stock traded): 2,313 of 3,353 missing stocks matched, 2,220 with dates. Combined: **4,503 of 5,671 stocks (79%) have
earnings dates — 2,342 still listed, 2,193 delisted** (first run: ~2,300, almost all still listed).
Still missing: 1,168 stocks (346 no name match, 694 ambiguous / no filing overlap, rest without 8-K 2.02 filings).

## Verdict: ❌ FAIL (item 2 only) — the edge survives, smaller

| | Dev CAGR | Max DD | Val CAGR | Max DD | Bootstrap > 0 | Holm p | Val at 0.20% |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **SPY** | **7.5%** | −55.2% | **14.9%** | −33.7% | – | – | – |
| EG30 — survivors only (earlier run) | 10.1% | −56.0% | 16.3% | −36.0% | 70% | 0.60 | 15.8% |
| **EG30 — with delisted** | **8.0%** | −57.3% | **16.2%** | −34.6% | **76%** | 0.48 | 15.5% |
| EG10 — with delisted | 8.1% | −60.2% | 13.0% | −38.3% | 32% | 0.68 | 12.3% |

EG30 passes items 1, 3, 4, 5: beats SPY in both periods (+0.5 / +1.3 pts a year), drawdown within 5 pts of SPY,
survives the stress cost, trade-level edge proven. It fails item 2: 76% of bootstrap resamples above zero (80% needed).

Trade level (all covered stocks): dev **+0.95R** [+0.42, +1.48], n 1,825 · val **+0.98R** [+0.28, +1.68], n 2,327
(survivors-only run: +1.18R / +1.21R).

## Survivorship measured directly (earnings-gap trades by today's status)
| | Still listed | Delisted |
| --- | --- | --- |
| Dev 2005–16 | +1.18R [+0.50, +1.86] (n 1,057) | **+0.64R** [+0.04, +1.23] (n 768) |
| Val 2017–25 | +1.21R [+0.38, +2.03] (n 1,975) | **−0.28R** [−0.56, +0.01] (n 352) |

Companies that later disappeared gave much weaker gaps — and in 2017–25, slightly negative. That is exactly the bias the
first run hid. Including them cut the development lead over SPY from +2.6 to +0.5 pts a year; validation barely moved.

## What it means
- **The earnings-gap edge is real but thin as a stand-alone system:** about SPY's return (+0.5 to +1.3 pts a year) with a
  similar drawdown — not proven beyond luck.
- Per trade it is still the strongest signal found (+1R on all covered stocks, incl. failed companies).
- Next steps per `earngap-full-preregistration.md`: it did not pass all 5 items, so **no 2026 check yet** and no
  stand-alone adoption. It stays the lead candidate as an **entry/ranking input** in the next-version package
  (original stop, 20–30 smaller positions), tested together with breakouts.

## Known limits
1,168 stocks still without dates (mostly small or unusual listings) · delisted stocks valued at their last close
(no −100% for bankruptcies) — so the delisted results are, if anything, still flattering · name matching can miss
renamed companies.

Rule register: "Earnings gap as its own entry setup" → 🟡 edge survives survivorship correction, ≈ SPY + 0.5–1.3 pts,
not statistically proven (2026-11-21). Live app unchanged (frozen to Jan 29, 2027).
