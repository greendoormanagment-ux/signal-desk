"""Half size in PRESSURE — pre-registered in backtest/pressure-half-size-preregistration.md (locked 2027-01-02, test 21).
G1 = buys in UPTREND only, 1% risk (live rule) · G2 = the same plus PRESSURE buys at 0.5% risk. Gate read at the signal-day close.
Same setup as run_round8e.py. Every price series is cut at 2025-12-31 before anything is computed, so 2026 stays sealed
(trades still open then are valued at the last 2025 close).
Usage: python run_round8g.py UNIVERSE_PKL OUT_DIR
"""
import datetime as dt, json, os, pickle, random, sys, time
import numpy as np, pandas as pd
import engine as E
from run_round8a import COST, TUNE, JUDGE, extra_cost, eq_stats, regimes
from run_round8b import ols_cluster

STOPS = {"A2 trail (live)": "A2", "original stop": "fixed"}
PERIODS = (("dev", TUNE), ("val", JUDGE))
SEEDS, MAX_POS, LAST = 10, 10, JUDGE[1]
ADOPT, KEEP, INC = "ADOPT G2", "KEEP G1", "INCONCLUSIVE"


def cut(df):
    return df[df.date <= LAST].reset_index(drop=True)


def verdict(r):
    """The locked rule for one stop. r[period] = {"G1": stats, "G2": stats, "pressure_entries": mean_ci}."""
    d = {p: r[p]["G2"]["cagr"] - r[p]["G1"]["cagr"] for p in ("dev", "val")}
    c1 = all(x >= 1.0 for x in d.values())
    c2 = all(r[p]["G2"]["max_dd"] >= r[p]["G1"]["max_dd"] - 2 for p in ("dev", "val"))
    c3 = r["dev"]["pressure_entries"].get("lo", -1) > 0 and r["val"]["pressure_entries"].get("mean_R", -1) > 0
    v = ADOPT if c1 and c2 and c3 else KEEP if all(x <= 0 for x in d.values()) else INC
    return v, {"1_cagr_+1.0_both": c1, "2_drawdown_within_2pts": c2, "3_pressure_trades_positive": c3}


def overall(vs):
    """The verdict needs both stops to agree."""
    return vs[0] if len(set(vs)) == 1 else INC


def crowding(trades, taken, cal, a, b, seed):
    """Replay the slots of one E.portfolio run (same seed, same shuffles) to find the UPTREND breakouts skipped with all slots full."""
    rnd = random.Random(seed); by_day = {}
    for t in trades:
        by_day.setdefault(t["entry_date"], []).append(t)
    for d in by_day:
        rnd.shuffle(by_day[d])
    got = {id(t) for t in taken}; pos = {}
    skip = behind = 0; days, days_behind = set(), set()
    for d in (d for d in cal if a <= d <= b):
        for k in [k for k, t in pos.items() if t["exit_date"] <= d]:
            pos.pop(k)
        for t in by_day.get(d, []):
            if id(t) in got:
                assert len(pos) < MAX_POS and t["sym"] not in pos, "slot replay does not match the engine"
                if t["exit_date"] > d:
                    pos[t["sym"]] = t
            elif len(pos) >= MAX_POS and t["sym"] not in pos and t["market"] == "UPTREND":
                skip += 1; days.add(d)
                if any(p["market"] == "PRESSURE" for p in pos.values()):
                    behind += 1; days_behind.add(d)
    return {"uptrend_skipped_full": skip, "of_those_pressure_held_a_slot": behind, "days_skipped": len(days), "days_pressure_held": len(days_behind),
            "taken": len(taken), "taken_pressure": sum(t["market"] == "PRESSURE" for t in taken)}


def main(pkl, out):
    t0 = time.time(); os.makedirs(out, exist_ok=True)
    U = pickle.load(open(pkl, "rb")); prices = {s: cut(d) for s, d in U["prices"].items()}; etf = {s: cut(d) for s, d in U["etf"].items()}
    prices = {s: d for s, d in prices.items() if len(d) >= 300}; del U
    spy, qqq = etf["SPY"], etf["QQQ"]; cal = list(spy.date)
    spy_c = spy.set_index("date").c; rsp_c = etf["RSP"].set_index("date").c
    idle = (dict(zip(spy.date, spy.o)), dict(zip(spy.date, spy.c)))
    mkt = E.market_status(spy, qqq); live = mkt["live"]; spy_close = dict(zip(spy.date, spy.c)); reg = regimes(spy)
    half = lambda d: 0.5 if live.get(d) == "PRESSURE" else 1.0
    print(f"{len(prices)} stocks, {min(d.date.iat[0] for d in prices.values())} to {max(d.date.iat[-1] for d in prices.values())}", flush=True)
    TR = {(g, s): [] for g in ("G1", "G2") for s in STOPS}
    for n_s, (sym, df) in enumerate(prices.items()):
        ind = E.indicators(df)
        dv = (df.v.rolling(50, min_periods=50).mean().shift(1) * df.c / 1e6).to_numpy()
        elig = (df.c.to_numpy() >= 5) & (np.nan_to_num(dv) >= 20) & (np.arange(len(df)) >= 252)
        dates = df.date.to_numpy()
        for g, block in (("G1", True), ("G2", False)):
            P0 = dict(E.BASE); P0.update(nosec_pass=True, breakout_only=True, mkt_mode="live", block_pressure=block)
            sig = E.evaluate(sym, df, ind, None, mkt, spy_close, P0)[["rating", "stop", "setup", "score", "market"]]
            for sn, sc in STOPS.items():
                P = dict(P0); P.update(stop=sc)
                for t in E.simulate_trades(sym, df, ind, sig, P, TUNE[0], JUDGE[1]):
                    k = int(np.searchsorted(dates, t["signal"]))
                    if not elig[k]:
                        continue
                    x = extra_cost(float(np.nan_to_num(dv[k])))
                    t["entry"] *= (1 + x); t["exit"] *= (1 - x); per = t["entry"] - t["stop"]
                    if per <= 0:
                        continue
                    t["Rn"] = ((t["exit"] * (1 - COST)) - t["entry"] * (1 + COST)) / per
                    TR[(g, sn)].append(t)
        E._PIT.pop(sym, None)
        if n_s % 1000 == 0:
            print(f"  {n_s} stocks ({time.time()-t0:.0f}s)", flush=True)
    closes = {s: prices[s].set_index("date").c.to_dict() for s in prices}

    def mean_ci(tr):
        if len(tr) < 30:
            return {"n": len(tr)}
        R = np.array([t["Rn"] for t in tr])
        b, se, _ = ols_cluster(R, np.ones((len(R), 1)), [t["sym"] for t in tr], [t["entry_date"][:7] for t in tr])
        return {"n": len(R), "mean_R": round(float(b[0]), 3), "lo": round(float(b[0] - 1.96 * se[0]), 3), "hi": round(float(b[0] + 1.96 * se[0]), 3)}

    in_reg = {"bull": lambda d: d in reg and reg[d][0] == "bull", "bear": lambda d: d in reg and reg[d][0] == "bear",
              "sideways": lambda d: d in reg and reg[d][0] == "sideways", "high volatility": lambda d: d in reg and reg[d][1]}

    def run(tr, a, b, risk_fn):
        st, rg, cr = [], [], []
        for k in range(SEEDS):
            eq, taken = E.portfolio(tr, closes, cal, a, b, max_pos=MAX_POS, cost=COST, seed=k, idle=idle, risk_fn=risk_fn)
            st.append(eq_stats(eq, spy_c, rsp_c)); r = eq.pct_change().dropna()
            rg.append({n: 100 * (float((1 + r[[f(d) for d in r.index]]).prod()) ** (252 / max(1, sum(f(d) for d in r.index))) - 1) for n, f in in_reg.items()})
            cr.append(crowding(tr, taken, cal, a, b, k))
        med = lambda rows, k: round(float(np.median([x[k] for x in rows if x.get(k) is not None])), 2)
        s = {k: med(st, k) for k in ("cagr", "vs_spy", "max_dd", "sharpe")}
        s["calmar"] = round(float(np.median([x["cagr"] / abs(x["max_dd"]) for x in st if x["max_dd"]])), 2)
        s["cagr_by_order"] = [x["cagr"] for x in st]
        s["annualized_by_regime"] = {k: med(rg, k) for k in in_reg}; s["slots"] = {k: med(cr, k) for k in cr[0]}
        return s

    res = {"asOf": dt.date.today().isoformat(), "prereg": "backtest/pressure-half-size-preregistration.md", "stocks": len(prices), "last_bar": cal[-1],
           "pressure_day_share_%": {p: round(100 * float(np.mean([live.get(d) == "PRESSURE" for d in cal if a <= d <= b])), 1) for p, (a, b) in PERIODS}, "stops": {}}
    for sn in STOPS:
        r = {}
        for pn, (a, b) in PERIODS:
            g1, g2 = ([t for t in TR[(g, sn)] if a <= t["entry_date"] <= b] for g in ("G1", "G2"))
            by = lambda m: [t for t in g2 if t["market"] == m]
            r[pn] = {"G1": run(g1, a, b, None), "G2": run(g2, a, b, half), "n_G1": len(g1), "n_G2": len(g2),
                     "pressure_entries": mean_ci(by("PRESSURE")), "uptrend_entries": mean_ci(by("UPTREND")),
                     "trades_by_regime": {n: {m: mean_ci([t for t in by(m) if f(t["signal"])]) for m in ("PRESSURE", "UPTREND")} for n, f in in_reg.items()}}
        r["cagr_G2_minus_G1"] = {p: round(r[p]["G2"]["cagr"] - r[p]["G1"]["cagr"], 2) for p in ("dev", "val")}
        r["verdict"], r["conditions"] = verdict(r); res["stops"][sn] = r
        print(f"\n== {sn}: {r['verdict']} {r['cagr_G2_minus_G1']} {r['conditions']}")
        for pn, _ in PERIODS:
            for k in ("G1", "G2", "pressure_entries", "uptrend_entries", "trades_by_regime"):
                print(f"  {pn} {k}: {r[pn][k]}")
    res["verdict"] = overall([res["stops"][s]["verdict"] for s in STOPS])
    print("\nOVERALL:", res["verdict"], "· PRESSURE share of days", res["pressure_day_share_%"])
    json.dump(res, open(os.path.join(out, f"round8g-{res['asOf']}.json"), "w"), indent=1, default=str)
    print(f"done {time.time()-t0:.0f}s")


if __name__ == "__main__":
    main(*sys.argv[1:3])
