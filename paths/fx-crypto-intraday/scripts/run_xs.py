"""P6 DEV STAGE ONLY. 2026 files are never loaded. usage: python3 -I run_xs.py OUT_JSON"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd, xs_rules as x
OUT = sys.argv[1]
K = 16; ALPHA = 0.05 / K; Q = 1 - ALPHA / 2; FEE = 6.0
HC = {"A": ("2021-02-01", "2023-06-30"), "B": ("2023-07-01", "2025-12-31")}
HF = {"A": ("2021-01-01", "2023-06-30"), "B": ("2023-07-01", "2025-12-31")}
rng = np.random.default_rng(20261227)

def ci_daily(v):
    L = 10; nb = int(np.ceil(len(v) / L)); res = []
    for _ in range(10):
        st = rng.integers(0, len(v), size=(1000, nb)); ix = (st[:, :, None] + np.arange(L)) % len(v)
        res.append(v[ix.reshape(1000, -1)[:, :len(v)]].mean(axis=1))
    m = np.concatenate(res); return [float(np.quantile(m, ALPHA / 2)), float(np.quantile(m, 1 - ALPHA / 2))]

def random_rank_null(P, k):
    acc = np.zeros(2000)
    for p in P:
        r = np.array([p["ret"][s] for s in p["uni"]]); n = len(r)
        o = np.argsort(rng.random((2000, n)), axis=1)
        acc += (r[o[:, :k]].sum(1) - r[o[:, k:2 * k]].sum(1)) * 0.5 / k * 1e4
    return acc / len(P)

def evaluate(P, k, half, a, b, cal_days, bar, kind, sharpe_days):
    gross = np.array([sum(w * p["ret"].get(s, 0.0) for s, w in p["w"].items()) * 1e4 for p in P])
    cost = np.zeros(len(P)); prev = {}
    for i, p in enumerate(P):
        if kind == "crypto":
            keys = set(p["w"]) | set(prev); cost[i] = FEE * sum(abs(p["w"].get(s, 0) - prev.get(s, 0)) for s in keys)
            prev = p["w"] if (i == 0 or (p["t"] - P[i - 1]["t"]) == pd.Timedelta(hours=hold_h)) else {}
            prev = p["w"]
        else:
            cost[i] = sum(abs(w) * p["cost_bps"][s] for s, w in p["w"].items())
    net = gross - cost; days = pd.Series([p["t"].normalize() for p in P])
    def daily(vals, excl=None):
        d = pd.Series(np.asarray(vals), index=pd.DatetimeIndex(days)).groupby(level=0).sum().reindex(cal_days, fill_value=0.0)
        if excl: d = d[(d.index < excl[0]) | (d.index > excl[1])]
        return d
    d = daily(net); d2 = daily(gross - 2 * cost)
    out = {"periods": len(P), "gross_per_period_bps": float(gross.mean()), "gross_t": float(gross.mean() / (gross.std(ddof=1) / np.sqrt(len(gross)))),
           "cost_per_period_bps": float(cost.mean()), "net_per_period_bps": float(net.mean()), "mean_daily_net_bps": float(d.mean()),
           "mean_daily_net_bps_2x_cost": float(d2.mean()), "daily_ci": ci_daily(d.values),
           "net_daily_sharpe": float(d.mean() / d.std() * np.sqrt(sharpe_days)), "passes_bar": bool(d.mean() >= bar),
           "by_year_mean_daily_net": {str(y): float(g.mean()) for y, g in d.groupby(d.index.year)}}
    null = random_rank_null(P, k); out["null_p"] = float(np.quantile(null, Q)); out["beats_null"] = bool(gross.mean() > np.quantile(null, Q))
    if kind == "crypto":
        ex = (pd.Timestamp("2022-05-01", tz="UTC"), pd.Timestamp("2022-06-30", tz="UTC"))
        if pd.Timestamp(a, tz="UTC") <= ex[1] and pd.Timestamp(b, tz="UTC") >= ex[0]:
            dx = daily(net, ex); out["mean_daily_net_excl_LUNA_window"] = float(dx.mean()); out["passes_bar_excl_LUNA"] = bool(dx.mean() >= bar)
    return out

res = {"spec": "P6 in LEDGER.md", "stage": "dev only", "alpha": ALPHA}
for name, (lb, hold_h, sign) in {"Y1": (4, 4, -1), "Y2": (24, 8, +1)}.items():
    res[name] = {}
    for h, (a, b) in HC.items():
        P = x.crypto_periods("data/xs_crypto", lb, hold_h, a, b, sign=sign)
        cal = pd.date_range(a, b, tz="UTC")
        res[name][h] = evaluate(P, 4, h, a, b, cal, 10.0, "crypto", 365)
res["Y3"] = {}
for h, (a, b) in HF.items():
    P = x.fx_periods("data/fx", a, b); cal = pd.bdate_range(a, b, tz="UTC")
    res["Y3"][h] = evaluate(P, 2, h, a, b, cal, 2.0, "fx", 252)
json.dump(res, open(OUT, "w"), indent=1)
for nm in ("Y1", "Y2", "Y3"):
    for h in "AB":
        r = res[nm][h]
        print(nm, h, "periods", r["periods"], "gross/period %.2f (t %.2f) cost %.2f net %.2f | daily %.2f (2x cost %.2f) CI [%.1f,%.1f] | beats_null %s | sharpe %.2f | pass %s" % (
            r["gross_per_period_bps"], r["gross_t"], r["cost_per_period_bps"], r["net_per_period_bps"], r["mean_daily_net_bps"], r["mean_daily_net_bps_2x_cost"],
            r["daily_ci"][0], r["daily_ci"][1], r["beats_null"], r["net_daily_sharpe"], r["passes_bar"]), ("| excl LUNA: %.2f" % r["mean_daily_net_excl_LUNA_window"] if "mean_daily_net_excl_LUNA_window" in r else ""))
        print("    by year:", {y: round(v, 1) for y, v in r["by_year_mean_daily_net"].items()})
