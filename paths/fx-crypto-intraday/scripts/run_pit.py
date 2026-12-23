"""P7 DEV STAGE ONLY. No 2026 data exists in the panel. usage: python3 -I run_pit.py OUT_JSON"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd, pit_rules as r
OUT = sys.argv[1]
K = 17; ALPHA = 0.05 / K; Q = 1 - ALPHA / 2; FEE = 6.0; BAR = 10.0; ZNEED = 2.97
H = {"A": ("2021-02-01", "2023-06-30"), "B": ("2023-07-01", "2025-12-31")}
rng = np.random.default_rng(20261228)

def ci_daily(v):
    L = 10; nb = int(np.ceil(len(v) / L)); res = []
    for _ in range(10):
        st = rng.integers(0, len(v), size=(1000, nb)); ix = (st[:, :, None] + np.arange(L)) % len(v)
        res.append(v[ix.reshape(1000, -1)[:, :len(v)]].mean(axis=1))
    m = np.concatenate(res); return [float(np.quantile(m, ALPHA / 2)), float(np.quantile(m, 1 - ALPHA / 2))]

def nw_t(x, lags=3):
    x = np.asarray(x) - np.mean(x); n = len(x); v = x @ x / n
    for l in range(1, lags + 1): v += 2 * (1 - l / (lags + 1)) * (x[l:] @ x[:-l]) / n
    return float(np.mean(x + 0) * 0) if v <= 0 else None

def nwt(x, lags=3):
    m = np.mean(x); xc = np.asarray(x) - m; n = len(xc); v = xc @ xc / n
    for l in range(1, lags + 1): v += 2 * (1 - l / (lags + 1)) * (xc[l:] @ xc[:-l]) / n
    return float(m / np.sqrt(v / n))

def null_rank(P, k):
    acc = np.zeros(2000)
    for p in P:
        rr = np.array([p["ret"][s] for s in p["uni"]]); o = np.argsort(rng.random((2000, len(rr))), axis=1)
        acc += (rr[o[:, -k:]].sum(1) - rr[o[:, :k]].sum(1)) * 0.5 / k * 1e4
    return acc / len(P)

def evaluate(P, a, b, fee):
    gross = np.array([sum(w * p["ret"].get(s, 0.0) for s, w in p["w"].items()) * 1e4 for p in P])
    fund = np.array([-sum(w * p["fund"].get(s, 0.0) for s, w in p["w"].items()) * 1e4 for p in P])
    cost = np.zeros(len(P)); prev = {}
    for i, p in enumerate(P):
        keys = set(p["w"]) | set(prev); cost[i] = fee * sum(abs(p["w"].get(s, 0) - prev.get(s, 0)) for s in keys); prev = p["w"]
    net = gross + fund - cost
    cal = pd.date_range(a, b, tz="UTC"); days = pd.DatetimeIndex([p["t"].normalize() for p in P])
    def daily(v, excl=None):
        d = pd.Series(np.asarray(v), index=days).groupby(level=0).sum().reindex(cal, fill_value=0.0)
        return d[(d.index < excl[0]) | (d.index > excl[1])] if excl else d
    d = daily(net); ex = (pd.Timestamp("2022-05-01", tz="UTC"), pd.Timestamp("2022-06-30", tz="UTC"))
    contrib = {}
    for p in P:
        for s, w in p["w"].items(): contrib[s] = contrib.get(s, 0.0) + w * p["ret"].get(s, 0.0) * 1e4
    top3 = sorted(contrib, key=contrib.get, reverse=True)[:3]
    net_x3 = net - np.array([sum(w * p["ret"].get(s, 0.0) for s, w in p["w"].items() if s in top3) * 1e4 for p in P])
    null = null_rank(P, 4)
    res = {"periods": len(P), "gross_bps": float(gross.mean()), "funding_bps": float(fund.mean()), "cost_bps": float(cost.mean()), "net_bps": float(net.mean()),
           "gross_t_NW": nwt(gross), "mean_daily_net": float(d.mean()), "daily_ci": ci_daily(d.values), "sharpe": float(d.mean() / d.std() * np.sqrt(365)),
           "beats_null": bool(gross.mean() > np.quantile(null, Q)), "null_p": float(np.quantile(null, Q)),
           "mean_daily_net_excl_collapse_window": float(daily(net, ex).mean()), "top3_contributors": top3,
           "mean_daily_net_excl_top3_pnl": float(daily(net_x3).mean()),
           "by_year": {str(y): float(g.mean()) for y, g in d.groupby(d.index.year)}}
    res["passes"] = bool(res["mean_daily_net"] >= BAR and res["daily_ci"][0] > 0 and res["sharpe"] >= 1.5 and res["beats_null"] and res["gross_t_NW"] >= ZNEED
                         and res["mean_daily_net_excl_collapse_window"] >= BAR and res["mean_daily_net_excl_top3_pnl"] > 0)
    return res

out = {"spec": "P7 in LEDGER.md", "stage": "dev only", "alpha": ALPHA}
for h, (a, b) in H.items():
    P = r.periods("data/pit/panel.npz", a, b)
    out[h] = {"primary_cost6": evaluate(P, a, b, FEE), "stress_cost12": evaluate(P, a, b, 2 * FEE), "INFO_cost3": evaluate(P, a, b, 3.0)}
json.dump(out, open(OUT, "w"), indent=1)
for h in "AB":
    for lab in ("primary_cost6", "stress_cost12", "INFO_cost3"):
        x = out[h][lab]
        print(h, lab, "periods", x["periods"], "gross %.2f (NW t %.2f) fund %.2f cost %.2f net %.2f | daily %.2f CI [%.1f,%.1f] sharpe %.2f | null %s | exCollapse %.2f exTop3 %.2f | pass %s" % (
            x["gross_bps"], x["gross_t_NW"], x["funding_bps"], x["cost_bps"], x["net_bps"], x["mean_daily_net"], x["daily_ci"][0], x["daily_ci"][1], x["sharpe"], x["beats_null"],
            x["mean_daily_net_excl_collapse_window"], x["mean_daily_net_excl_top3_pnl"], x["passes"]))
    print("   by year (primary):", {y: round(v, 1) for y, v in out[h]["primary_cost6"]["by_year"].items()}, "top3:", out[h]["primary_cost6"]["top3_contributors"])
