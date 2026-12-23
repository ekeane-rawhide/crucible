"""P3 DEV STAGE ONLY. usage: python3 -I run_p3.py DATA_DIR OUT_JSON"""
import sys, json
sys.path.insert(0, __import__("os").path.dirname(__file__))
import numpy as np, pandas as pd, p3_trades as p
D, OUT = sys.argv[1], sys.argv[2]
K = 10; ALPHA = 0.05 / K; COST, STRESS, MAKER = 10.0, 20.0, 4.0; NEED = 10.0
H = {"A": ("2022-01-01", "2023-12-31"), "B": ("2024-01-01", "2025-12-31")}
rng = np.random.default_rng(20261225)
df = p.load(D); o = df["open"].values; ts = df.index

def ci_daily(x):
    L = 10; nb = int(np.ceil(len(x) / L)); res = []
    for _ in range(10):
        st = rng.integers(0, len(x), size=(1000, nb)); ix = (st[:, :, None] + np.arange(L)) % len(x)
        res.append(x[ix.reshape(1000, -1)[:, :len(x)]].mean(axis=1))
    m = np.concatenate(res); return [float(np.quantile(m, ALPHA / 2)), float(np.quantile(m, 1 - ALPHA / 2))]

def evaluate(T, half):
    a, b = H[half]; lo = pd.Timestamp(a, tz="UTC"); hi = pd.Timestamp(b, tz="UTC") + pd.Timedelta(days=1)
    S = [t for t in T if lo <= ts[t[0]] < hi]
    e = np.array([t[0] for t in S]); x = np.array([t[1] for t in S]); s = np.array([t[2] for t in S])
    g = s * (o[x] / o[e] - 1) * 1e4; days = pd.date_range(a, b, tz="UTC")
    def daily(cost): return pd.Series(g - cost, index=ts[x].normalize()).groupby(level=0).sum().reindex(days, fill_value=0.0).values
    d = daily(COST); dur = x - e; ie = np.where((ts >= lo) & (ts < hi))[0]
    c1 = np.empty(2000); c2 = np.empty(2000); r = o[x] / o[e] - 1
    for k in range(2000):
        ee = rng.integers(ie[0], ie[-1] - dur.max() - 2, size=len(e)); c1[k] = (rng.permutation(s) * (o[ee + dur] / o[ee] - 1)).mean() * 1e4
        c2[k] = (rng.permutation(s) * r).mean() * 1e4
    q = 1 - ALPHA / 2; tpd = len(S) / len(days); se = g.std(ddof=1) / np.sqrt(len(g))
    ci = ci_daily(d); sh = d.mean() / d.std() * np.sqrt(365)
    return {"n": len(S), "trades_per_day": round(tpd, 2), "gross_mean_bps": float(g.mean()), "gross_t_two_sided": float(g.mean() / se),
            "hit_rate": float((g > 0).mean()), "needed_gross_for_10bps_day": float(COST + NEED / tpd),
            "mean_daily_net_10": float(d.mean()), "mean_daily_net_20": float(daily(STRESS).mean()), "mean_daily_net_maker4_UPPER_BOUND": float(daily(MAKER).mean()),
            "daily_ci_99.5": ci, "control1_random_times_p99.75": float(np.quantile(c1, q)), "control2_same_times_permuted_signs_p99.75": float(np.quantile(c2, q)),
            "beats_control1": bool(g.mean() > np.quantile(c1, q)), "beats_control2": bool(g.mean() > np.quantile(c2, q)),
            "net_daily_sharpe": float(sh), "passes_bar_10bps": bool(d.mean() >= NEED)}

res = {"spec": "P3 in LEDGER.md", "stage": "dev only", "alpha": ALPHA}
for nm, f in (("H1", p.h1), ("H4", p.h4), ("H7", p.h7)):
    T = f(df); res[nm] = {h: evaluate(T, h) for h in "AB"}
json.dump(res, open(OUT, "w"), indent=1)
for nm in ("H1", "H4", "H7"):
    for h in "AB":
        x = res[nm][h]
        print(nm, h, "n", x["n"], "tpd", x["trades_per_day"], "gross %.2f (t %.2f) hit %.3f need %.1f | daily10 %.1f daily20 %.1f makerUB %.1f CI [%.1f,%.1f] | beat c1 %s c2 %s | sharpe %.2f | pass %s" % (
            x["gross_mean_bps"], x["gross_t_two_sided"], x["hit_rate"], x["needed_gross_for_10bps_day"], x["mean_daily_net_10"], x["mean_daily_net_20"],
            x["mean_daily_net_maker4_UPPER_BOUND"], x["daily_ci_99.5"][0], x["daily_ci_99.5"][1], x["beats_control1"], x["beats_control2"], x["net_daily_sharpe"], x["passes_bar_10bps"]))
