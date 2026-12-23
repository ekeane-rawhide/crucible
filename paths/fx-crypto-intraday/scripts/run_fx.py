"""P5 DEV STAGE ONLY (Dev A, Dev B). 2026 data (holdout, forward) is never loaded. usage: python3 -I run_fx.py DATA_DIR OUT_JSON"""
import sys, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd, fx_trades as fx
D, OUT = sys.argv[1], sys.argv[2]
K = 13; ALPHA = 0.05 / K; NEED = 2.0; Q = 1 - ALPHA / 2
H = {"A": ("2021-01-01", "2023-06-30"), "B": ("2023-07-01", "2025-12-31")}
rng = np.random.default_rng(20261226)
PAIRS = list(fx.PIP); data = {p: fx.load(D, p) for p in PAIRS}

def ci_daily(x):
    L = 10; nb = int(np.ceil(len(x) / L)); res = []
    for _ in range(10):
        st = rng.integers(0, len(x), size=(1000, nb)); ix = (st[:, :, None] + np.arange(L)) % len(x)
        res.append(x[ix.reshape(1000, -1)[:, :len(x)]].mean(axis=1))
    m = np.concatenate(res); return [float(np.quantile(m, ALPHA / 2)), float(np.quantile(m, 1 - ALPHA / 2))]

def run(kind, half):
    a, b = H[half]; lo = pd.Timestamp(a, tz="UTC"); hi = pd.Timestamp(b, tz="UTC") + pd.Timedelta(days=1)
    days = pd.bdate_range(a, b, tz="UTC")
    rows = []; per_pair = {}; ctrl_inputs = {}
    for p in PAIRS:
        df = data[p]; T = [t for t in fx.trades(df, kind) if lo <= t[0] < hi]
        if not T: continue
        ent = np.array([t[3] for t in T]); ext = np.array([t[4] for t in T]); side = np.array([t[2] for t in T])
        g = side * (ext / ent - 1) * 1e4
        cost = fx.COST_PIPS[p] * fx.PIP[p] / ent * 1e4
        sp = df["spread"]; obs = np.array([(sp.get(t[0], np.nan) + sp.get(t[1], np.nan)) / 2 for t in T]) / ent * 1e4
        obs = np.where(np.isfinite(obs), obs, cost)
        per_pair[p] = {"n": len(T), "gross_mean_bps": float(g.mean()), "hit": float((g > 0).mean())}
        for t, gi, ci, oi in zip(T, g, cost, obs): rows.append((t[1].normalize(), p, gi, ci, oi))
        # control inputs: durations in rows and entry row indices
        idx = df.index; e_i = idx.get_indexer([t[0] for t in T]); x_i = idx.get_indexer([t[1] for t in T])
        ctrl_inputs[p] = (e_i, x_i, side, ent, ext, np.where((idx >= lo) & (idx < hi))[0])
    R = pd.DataFrame(rows, columns=["day", "pair", "gross", "cost", "obs"])
    def daily(col_cost, mult=1.0):
        net = (R.gross - mult * R[col_cost]) / 3.0
        return net.groupby(R.day).sum().reindex(days, fill_value=0.0).values
    d = daily("cost"); d2 = daily("cost", 2.0); dobs = daily("obs")
    gm = R.gross.mean(); se = R.gross.std(ddof=1) / np.sqrt(len(R))
    c1 = np.empty(2000); c2 = np.empty(2000)
    for k in range(2000):
        s1 = []; s2 = []
        for p, (e_i, x_i, side, ent, ext, win) in ctrl_inputs.items():
            dur = x_i - e_i; r = ext / ent - 1
            s2.append(rng.permutation(side) * r)
            ee = rng.integers(win[0], win[-1] - dur.max() - 2, size=len(e_i)); px = data[p]["open"].values
            s1.append(rng.permutation(side) * (px[ee + dur] / px[ee] - 1))
        c1[k] = np.concatenate(s1).mean() * 1e4; c2[k] = np.concatenate(s2).mean() * 1e4
    sh = d.mean() / d.std() * np.sqrt(252)
    return {"n_trades": len(R), "gross_mean_bps": float(gm), "gross_t": float(gm / se), "hit": float((R.gross > 0).mean()),
            "net_per_trade_bps": float((R.gross - R.cost).mean()), "mean_daily_net_bps": float(d.mean()),
            "mean_daily_net_bps_2x_cost": float(d2.mean()), "mean_daily_net_bps_observed_spread": float(dobs.mean()),
            "daily_ci_99.8": ci_daily(d), "control1_p99.81": float(np.quantile(c1, Q)), "control2_p99.81": float(np.quantile(c2, Q)),
            "beats_control1": bool(gm > np.quantile(c1, Q)), "beats_control2": bool(gm > np.quantile(c2, Q)),
            "net_daily_sharpe": float(sh), "passes_2bps": bool(d.mean() >= NEED), "per_pair": per_pair}

res = {"spec": "P5 in LEDGER.md", "stage": "dev only", "alpha": ALPHA}
for kind in ("X1", "X2", "X3"):
    res[kind] = {h: run(kind, h) for h in "AB"}
json.dump(res, open(OUT, "w"), indent=1)
for kind in ("X1", "X2", "X3"):
    for h in "AB":
        x = res[kind][h]
        print(kind, h, "n", x["n_trades"], "gross %.2f (t %.2f) hit %.3f net/trade %.2f | daily %.2f (2x cost %.2f, obs spread %.2f) CI [%.1f,%.1f] | beat c1 %s c2 %s | sharpe %.2f | pass %s" % (
            x["gross_mean_bps"], x["gross_t"], x["hit"], x["net_per_trade_bps"], x["mean_daily_net_bps"], x["mean_daily_net_bps_2x_cost"],
            x["mean_daily_net_bps_observed_spread"], x["daily_ci_99.8"][0], x["daily_ci_99.8"][1], x["beats_control1"], x["beats_control2"], x["net_daily_sharpe"], x["passes_2bps"]))
        print("    per pair gross:", {p: (v["n"], round(v["gross_mean_bps"], 2)) for p, v in x["per_pair"].items()})
