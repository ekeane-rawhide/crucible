"""P2 DEV STAGE ONLY (Dev A, Dev B). Holdout H and forward F are not touched by this script.
usage: python3 -I run_p2.py DATA_DIR OUT_JSON
"""
import sys, json
import numpy as np, pandas as pd
D, OUT = sys.argv[1], sys.argv[2]
K = 7; ALPHA = 0.05 / K; COST, STRESS, MAKER = 10.0, 20.0, 4.0; NEED = 167.0
HALVES = {"A": ("2022-01-01", "2023-12-31"), "B": ("2024-01-01", "2025-12-31")}
rng = np.random.default_rng(20261224)
df = pd.read_csv(f"{D}/BTCUSDT_1m.csv", parse_dates=["ts"]).set_index("ts")
df = df.reindex(pd.date_range(df.index.min(), df.index.max(), freq="1min"))
df["close"] = df["close"].ffill()
for c in ("open", "high", "low"): df[c] = df[c].fillna(df["close"])
df["volume"] = df["volume"].fillna(0.0)
o, c, v = df["open"].values, df["close"].values, df["volume"].values; n = len(c); ts = df.index
lr = np.diff(np.log(c), prepend=np.nan)
sig = pd.Series(lr).rolling(1440, min_periods=1440).std().values

def seq(sig_idx, sides, hold):
    T = []; free = 0
    for i, s in zip(sig_idx, sides):
        if i < free or i + 1 + hold >= n: continue
        T.append((i + 1, i + 1 + hold, s)); free = i + 1 + hold
    return T

def f1():
    sh = pd.Series(sig[::60]); thr = sh.shift(1).rolling(2160, min_periods=2160).quantile(0.667).values
    thr = np.repeat(thr, 60)[:n]
    r15 = np.full(n, np.nan); r15[15:] = c[15:] / c[:-15] - 1
    ok = np.isfinite(sig) & np.isfinite(thr) & (np.abs(r15) > 3 * sig * np.sqrt(15)) & (sig > thr)
    idx = np.where(ok)[0]; return seq(idx, -np.sign(r15[idx]).astype(int), 15)

def f2():
    med = pd.Series(v).shift(1).rolling(60, min_periods=60).median().values
    ok = np.isfinite(sig) & np.isfinite(med) & (v > 5 * med) & (np.abs(lr) > 3 * sig)
    idx = np.where(ok)[0]; return seq(idx, np.sign(lr[idx]).astype(int), 5)

def f3():
    hours = np.where(ts.minute == 0)[0]; hours = hours[hours + 60 < n]
    hr = pd.DataFrame({"i": hours, "t": ts[hours], "r": o[hours + 60] / o[hours] - 1}); hr["h"] = hr.t.dt.hour
    T = []
    for ms in pd.date_range("2024-01-01", "2025-12-01", freq="MS", tz="UTC"):  # dev only (through 2025-12)
        tr = hr[(hr.t >= ms - pd.Timedelta(days=730)) & (hr.t < ms)]
        m = tr.groupby("h").r.mean().sort_values(); short, long_ = list(m.index[:3]), list(m.index[-3:])
        te = hr[(hr.t >= ms) & (hr.t < ms + pd.offsets.MonthBegin(1))]
        for _, r in te.iterrows():
            if r.h in long_: T.append((int(r.i), int(r.i) + 60, 1))
            elif r.h in short: T.append((int(r.i), int(r.i) + 60, -1))
    return T

def ci_daily(x):
    L = 10; nb = int(np.ceil(len(x) / L)); res = []
    for _ in range(10):
        st = rng.integers(0, len(x), size=(1000, nb)); ix = (st[:, :, None] + np.arange(L)) % len(x)
        res.append(x[ix.reshape(1000, -1)[:, :len(x)]].mean(axis=1))
    m = np.concatenate(res); return [float(np.quantile(m, ALPHA / 2)), float(np.quantile(m, 1 - ALPHA / 2))]

def evaluate(T, half):
    a, b = HALVES[half]; lo = pd.Timestamp(a, tz="UTC"); hi = pd.Timestamp(b, tz="UTC") + pd.Timedelta(days=1)
    Ts = [t for t in T if lo <= ts[t[0]] < hi]
    if len(Ts) < 20: return {"n": len(Ts)}
    e = np.array([t[0] for t in Ts]); x = np.array([t[1] for t in Ts]); s = np.array([t[2] for t in Ts])
    g = s * (o[x] / o[e] - 1) * 1e4
    days = pd.date_range(a, b, tz="UTC")
    def daily(cost):
        p = pd.Series(g - cost, index=ts[x].normalize()).groupby(level=0).sum()
        return p.reindex(days, fill_value=0.0).values
    d = daily(COST)
    ie = np.where((ts >= lo) & (ts < hi))[0]; dur = x - e; ctrl = np.empty(2000)
    for k in range(2000):
        ee = rng.integers(ie[0], ie[-1] - dur.max() - 2, size=len(e)); ctrl[k] = (rng.permutation(s) * (o[ee + dur] / o[ee] - 1)).mean() * 1e4
    sh = d.mean() / d.std() * np.sqrt(365) if d.std() > 0 else None
    tpd = len(Ts) / len(days)
    return {"n": len(Ts), "trades_per_day": round(tpd, 2), "gross_mean_bps_per_trade": float(g.mean()),
            "needed_gross_per_trade_for_167bps_day": float(COST + NEED / tpd),
            "mean_daily_net_bps_10": float(d.mean()), "mean_daily_net_bps_20": float(daily(STRESS).mean()),
            "mean_daily_net_bps_maker4_UPPER_BOUND": float(daily(MAKER).mean()),
            "daily_ci": ci_daily(d), "control_gross_p99.64": float(np.quantile(ctrl, 1 - ALPHA / 2 / 2 * 2 / 2)),
            "beats_control": bool(g.mean() > np.quantile(ctrl, 1 - ALPHA / 2)), "net_daily_sharpe": None if sh is None else float(sh),
            "passes_167": bool(d.mean() >= NEED)}

res = {"spec": "P2 in LEDGER.md", "stage": "dev only"}
for name, T in (("F1", f1()), ("F2", f2()), ("F3", f3())):
    res[name] = {h: evaluate(T, h) for h in "AB"}
json.dump(res, open(OUT, "w"), indent=1); print(json.dumps(res, indent=1))
