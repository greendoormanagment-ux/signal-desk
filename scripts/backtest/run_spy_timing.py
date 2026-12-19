"""SPY timing test (research #1) — pre-registered in backtest/spy-timing-preregistration.md (locked 2026-12-19).
T1 10-month average · T2 200-day average · T3 absolute momentum (SPY vs cash, else TLT) · T4 Signal Desk's market gate.
Usage: python run_spy_timing.py ETF_DIR TBILL_JSON OUT_DIR
ETF_DIR holds SPY.csv.gz, QQQ.csv.gz, TLT.csv.gz (date,o,h,l,c,v; split+dividend adjusted).
TBILL_JSON = fiscaldata.treasury.gov avg_interest_rates for "Treasury Bills" (monthly average rate, %).
"""
import json, math, os, sys
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine as E

COST = 0.0005
DEV, VAL, Y26 = ("2005-01-01", "2016-12-31"), ("2017-01-01", "2025-12-31"), ("2026-01-01", "2026-12-31")
EPISODES = {"2008": ("2007-10-09", "2009-03-09"), "2020": ("2020-02-19", "2020-03-23"), "2022": ("2022-01-03", "2022-10-12")}


def load(d, s):
    df = pd.read_csv(os.path.join(d, f"{s}.csv.gz")).sort_values("date").drop_duplicates("date").reset_index(drop=True)
    for k in "ohlcv":
        df[k] = df[k].astype(float)
    return df


def cash_rate(dates, tb_json):
    rows = json.load(open(tb_json))["data"]
    m = pd.Series({r["record_date"][:7]: float(r["avg_interest_rate_amt"]) / 100 for r in rows}).sort_index()
    # a month's average is published at month end → use the previous month's figure (no look-ahead)
    out = []
    for d in dates:
        prev = (pd.Timestamp(d[:7] + "-01") - pd.Timedelta(days=1)).strftime("%Y-%m")
        v = m[m.index <= prev]
        out.append(v.iloc[-1] if len(v) else 0.0)
    return np.array(out) / 252


def month_end_flags(dates):
    m = np.array([d[:7] for d in dates])
    return np.r_[m[1:] != m[:-1], True]


def simulate(target, spy, tlt, rc):
    """target[t] = asset chosen at the close of day t ('SPY' / 'TLT' / 'CASH'), held from the next open.
    Returns daily equity (value at each close)."""
    o = {"SPY": spy.o.to_numpy(), "TLT": tlt.o.to_numpy()}
    c = {"SPY": spy.c.to_numpy(), "TLT": tlt.c.to_numpy()}
    n = len(target); eq = np.ones(n); v = 1.0; pos = "CASH"; sw = np.zeros(n, bool)
    for t in range(1, n):
        new = target[t - 1]
        v *= (o[pos][t] / c[pos][t - 1]) if pos != "CASH" else (1 + rc[t] / 2)     # overnight on yesterday's holding
        if new != pos:
            v *= (1 - COST) ** ((pos != "CASH") + (new != "CASH")); sw[t] = True; pos = new
        v *= (c[pos][t] / o[pos][t]) if pos != "CASH" else (1 + rc[t] / 2)          # open → close on today's holding
        eq[t] = v
    return eq, sw


def stats(eq, rc, dates, sw, held, a, b):
    idx = [i for i, d in enumerate(dates) if a <= d <= b]
    i0, i1 = idx[0], idx[-1]
    e = eq[i0 - 1:i1 + 1] / eq[i0 - 1]
    yrs = (pd.Timestamp(dates[i1]) - pd.Timestamp(dates[i0 - 1])).days / 365.25
    r = np.diff(e) / e[:-1]; ex = r - rc[i0:i1 + 1]
    dd = (e / np.maximum.accumulate(e) - 1).min()
    return {"cagr": round(100 * (e[-1] ** (1 / yrs) - 1), 2), "max_dd": round(100 * dd, 1),
            "sharpe": round(float(ex.mean() / ex.std() * math.sqrt(252)), 2) if ex.std() > 0 else None,
            "in_spy_%": round(100 * float(np.mean(held[i0:i1 + 1])), 1),
            "switches_per_yr": round(float(sw[i0:i1 + 1].sum()) / yrs, 1)}


def main(etf_dir, tb_json, out):
    os.makedirs(out, exist_ok=True)
    spy, qqq, tlt = load(etf_dir, "SPY"), load(etf_dir, "QQQ"), load(etf_dir, "TLT")
    dates = list(spy.date)
    qqq = qqq.set_index("date").reindex(dates).ffill().reset_index().rename(columns={"index": "date"})
    tlt = tlt.set_index("date").reindex(dates).ffill().bfill().reset_index().rename(columns={"index": "date"})
    rc = cash_rate(dates, tb_json)
    c = spy.c.to_numpy(); me = month_end_flags(dates); n = len(dates)

    def monthly_sma(months):
        tgt, cur, closes = [], "CASH", []
        for t in range(n):
            if me[t]:
                closes.append(c[t])
                if len(closes) >= months:
                    cur = "SPY" if c[t] > np.mean(closes[-months:]) else "CASH"
            tgt.append(cur)
        return tgt

    def daily_sma(days):
        s = pd.Series(c).rolling(days).mean().to_numpy()
        return ["SPY" if (s[t] == s[t] and c[t] > s[t]) else "CASH" for t in range(n)]

    def abs_mom():
        cashidx = np.cumprod(1 + rc); tgt, cur, ends = [], "CASH", []
        for t in range(n):
            if me[t]:
                ends.append(t)
                if len(ends) >= 13:
                    k = ends[-13]
                    cur = "SPY" if c[t] / c[k] - 1 > cashidx[t] / cashidx[k] - 1 else "TLT"
            tgt.append(cur)
        return tgt

    def gate():
        st = E.market_status(spy[["date", "c", "v"]], qqq[["date", "c", "v"]])["live"]
        return ["CASH" if st.get(d, "CORRECTION") == "CORRECTION" else "SPY" for d in dates]

    variants = {"T1 10-month average": monthly_sma(10), "T2 200-day average": daily_sma(200),
                "T3 absolute momentum (else TLT)": abs_mom(), "T4 Signal Desk gate": gate()}
    neighbours = {"T1 8-month": monthly_sma(8), "T1 12-month": monthly_sma(12),
                  "T2 150-day": daily_sma(150), "T2 250-day": daily_sma(250)}
    spy_eq = c / c[0]; nosw = np.zeros(n, bool); allin = np.ones(n, bool)
    res = {"asOf": pd.Timestamp.today().strftime("%Y-%m-%d"), "prereg": "backtest/spy-timing-preregistration.md",
           "data_end": dates[-1], "SPY": {}, "variants": {}, "neighbours": {}}
    for pn, (a, b) in (("dev", DEV), ("val", VAL), ("2026_context", Y26)):
        res["SPY"][pn] = stats(spy_eq, rc, dates, nosw, allin, a, b)

    def full(tgt):
        eq, sw = simulate(tgt, spy, tlt, rc); held = np.array([x == "SPY" for x in tgt])
        held = np.r_[False, held[:-1]]                                  # held during day t = decided at t-1
        r = {pn: stats(eq, rc, dates, sw, held, a, b) for pn, (a, b) in (("dev", DEV), ("val", VAL), ("2026_context", Y26))}
        r["episodes"] = {}
        for k, (a, b) in EPISODES.items():
            i0, i1 = dates.index(a), dates.index(b)
            r["episodes"][k] = {"strategy_%": round(100 * (eq[i1] / eq[i0] - 1), 1), "spy_%": round(100 * (c[i1] / c[i0] - 1), 1)}
        for pn, (a, b) in (("dev", DEV), ("val", VAL)):
            idx = [i for i, d in enumerate(dates) if a <= d <= b]
            rel = [(eq[i] / eq[i - 252]) - (c[i] / c[i - 252]) for i in idx if i >= 252]
            r[pn]["worst_12m_vs_spy_pts"] = round(100 * min(rel), 1)
        return r

    for k, tgt in variants.items():
        res["variants"][k] = full(tgt)
    for k, tgt in neighbours.items():
        res["neighbours"][k] = full(tgt)
    S = res["SPY"]
    for k, r in res["variants"].items():
        a = all(r[p]["max_dd"] >= S[p]["max_dd"] + 10 for p in ("dev", "val"))
        b = all(r[p]["cagr"] >= S[p]["cagr"] - 1.5 for p in ("dev", "val"))
        cc = all((r[p]["sharpe"] or -9) >= (S[p]["sharpe"] or 9) for p in ("dev", "val"))
        d = True
        if k.startswith("T1"):
            d = all(res["neighbours"][x][p]["max_dd"] >= S[p]["max_dd"] + 10 for x in ("T1 8-month", "T1 12-month") for p in ("dev", "val"))
        if k.startswith("T2"):
            d = all(res["neighbours"][x][p]["max_dd"] >= S[p]["max_dd"] + 10 for x in ("T2 150-day", "T2 250-day") for p in ("dev", "val"))
        r["checks"] = {"a_drawdown_10pts": a, "b_cagr_within_1.5": b, "c_sharpe": cc, "d_robust": d}
        r["verdict"] = "PASS" if (a and b and cc and d) else "FAIL" if (not a or not b) else "INCONCLUSIVE"
        r["beats_spy_both"] = all(r[p]["cagr"] > S[p]["cagr"] for p in ("dev", "val"))
    json.dump(res, open(os.path.join(out, f"spy-timing-{res['asOf']}.json"), "w"), indent=1)
    print("SPY", S)
    for grp in ("variants", "neighbours"):
        for k, r in res[grp].items():
            print(f"{k:34s} {r.get('verdict','')[:12]:12s} dev {r['dev']} | val {r['val']} | 2026 {r['2026_context']['cagr']}/{r['2026_context']['max_dd']}")
            print(f"{'':34s} episodes {r['episodes']} checks {r.get('checks')}")


if __name__ == "__main__":
    main(*sys.argv[1:4])
