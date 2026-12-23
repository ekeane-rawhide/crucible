"""Runs the P1 pre-registration (LEDGER.md) exactly as written. No parameters are swept.
usage: python3 -I run_p1.py DATA_DIR OUT_JSON
Implementation notes (disclosed): 16 missing 5m bars per symbol are filled flat from the
previous close. C2 uses STRICT inequality against the 20/80 percentile thresholds because
funding sits on a constant floor much of the time and ties would trigger on the baseline.
"""
import sys, json
import numpy as np, pandas as pd

D, OUT = sys.argv[1], sys.argv[2]
COST, STRESS, MAKER = 20.0, 40.0, 4.0
SPLITS = {"A": ("2022-01-01", "2024-06-30"), "B": ("2024-07-01", "2026-11-30")}
rng = np.random.default_rng(20261223)
NBOOT, NCTRL, ALPHA = 10000, 2000, 0.05 / 3


def load(sym):
    df = pd.read_csv(f"{D}/{sym}_5m.csv", parse_dates=["ts"]).set_index("ts")
    full = pd.date_range(df.index.min(), df.index.max(), freq="5min")
    df = df.reindex(full)
    df["close"] = df["close"].ffill()
    for c in ("open", "high", "low"):
        df[c] = df[c].fillna(df["close"])
    return df


def gross_bps(o, e, x, side):
    return side * (o[x] / o[e] - 1) * 1e4


def rsi_wilder(c, n=14):
    d = np.diff(c, prepend=np.nan)
    up = pd.Series(np.where(d > 0, d, 0.0)).ewm(alpha=1 / n, adjust=False, min_periods=n).mean()
    dn = pd.Series(np.where(d < 0, -d, 0.0)).ewm(alpha=1 / n, adjust=False, min_periods=n).mean()
    return (100 - 100 / (1 + up / dn)).values


def trades_c0(o, c):
    r = rsi_wilder(c); n = len(c); T = []; i = 15
    while i < n - 14:
        if r[i] < 30:
            e = i + 1; j = e
            while j < n - 2:
                if r[j] > 50 or j - e + 1 == 12:
                    break
                j += 1
            T.append((e, j + 1, 1)); i = j + 1
        else:
            i += 1
    return T


def trades_c1(df):
    o = df["open"]; idx = df.index; pos = {t: k for k, t in enumerate(idx)}
    days = pd.date_range(idx[0].normalize(), idx[-1].normalize() - pd.Timedelta(days=1))
    T, rf, rl = [], [], []
    for d in days:
        t0, t1, t23, tn = d, d + pd.Timedelta(hours=1), d + pd.Timedelta(hours=23), d + pd.Timedelta(days=1)
        if tn not in pos or t23 not in pos: continue
        k0, k1, k23, kn = pos[t0], pos[t1], pos[t23], pos[tn]
        r1 = o.iloc[k1] / o.iloc[k0] - 1; r2 = o.iloc[kn] / o.iloc[k23] - 1
        rf.append(r1); rl.append(r2)
        T.append((k23, kn, 1 if r1 > 0 else -1))
    return T, np.array(rf), np.array(rl)


def trades_c6(o, c):
    n = len(c); lr = np.diff(np.log(c), prepend=np.nan)
    sig = pd.Series(lr).rolling(288, min_periods=288).std().values
    thr_hi = pd.Series(sig).shift(1).rolling(25920, min_periods=25920).quantile(0.667).values
    thr_lo = pd.Series(sig).shift(1).rolling(25920, min_periods=25920).quantile(0.333).values
    T, tier = [], []; i = 300
    while i < n - 14:
        rp = c[i] / c[i - 12] - 1
        if np.isfinite(sig[i]) and abs(rp) > 2 * sig[i] * np.sqrt(12):
            T.append((i + 1, i + 13, -1 if rp > 0 else 1))
            if np.isnan(thr_hi[i]): tier.append("na")
            elif sig[i] > thr_hi[i]: tier.append("top")
            elif sig[i] < thr_lo[i]: tier.append("low")
            else: tier.append("mid")
            i += 13
        else:
            i += 1
    return T, np.array(tier)


def trades_c2(df, sym):
    f = pd.read_csv(f"{D}/{sym}_funding.csv")
    t = pd.to_datetime(f["calc_time"], unit="ms", utc=True).dt.round("5min")
    r = pd.Series(f["last_funding_rate"].values, index=pd.DatetimeIndex(t))
    r = r[~r.index.duplicated()]
    pos = {ts: k for k, ts in enumerate(df.index)}
    rv = r.values; tv = r.index; T = []
    for k in range(271, len(rv)):
        win = rv[k - 270:k]; prev = rv[k - 1]
        q80, q20 = np.quantile(win, 0.8), np.quantile(win, 0.2)
        side = -1 if prev > q80 else (1 if prev < q20 else 0)
        if side == 0: continue
        Tt = pd.Timestamp(tv[k]); te = Tt - pd.Timedelta(minutes=30)
        if te in pos and Tt in pos: T.append((pos[te], pos[Tt], side))
    return T


def nw_t(x, y, lags=5):
    X = np.column_stack([np.ones_like(x), x]); b = np.linalg.lstsq(X, y, rcond=None)[0]
    u = y - X @ b; n = len(y); XtXi = np.linalg.inv(X.T @ X)
    S = (X * u[:, None]).T @ (X * u[:, None])
    for l in range(1, lags + 1):
        w = 1 - l / (lags + 1); G = (X[l:] * u[l:, None]).T @ (X[:-l] * u[:-l, None]); S += w * (G + G.T)
    V = XtXi @ S @ XtXi
    return float(b[1]), float(b[1] / np.sqrt(V[1, 1]))


def block_ci(x, tpd):
    n = len(x)
    if n < 20: return [None, None]
    bl = int(max(1, round(10 * tpd))); nb = int(np.ceil(n / bl)); means = []
    for _ in range(NBOOT // 1000):
        st = rng.integers(0, n, size=(1000, nb))
        ix = (st[:, :, None] + np.arange(bl)[None, None, :]) % n
        means.append(x[ix.reshape(1000, -1)[:, :n]].mean(axis=1))
    m = np.concatenate(means)
    return [float(np.quantile(m, ALPHA / 2)), float(np.quantile(m, 1 - ALPHA / 2))]


def control(o, T_slice, N):
    e = np.array([t[0] for t in T_slice]); x = np.array([t[1] for t in T_slice]); s = np.array([t[2] for t in T_slice])
    dur = x - e; n = len(e); lo, hi = 0, N - dur.max() - 2; res = np.empty(NCTRL)
    for k in range(NCTRL):
        ee = rng.integers(lo, hi, size=n); ss = rng.permutation(s)
        res[k] = (ss * (o[ee + dur] / o[ee] - 1)).mean() * 1e4
    return res


def stats(name, T, df, half, tiers=None):
    a, b = SPLITS[half]; ts = df.index; o = df["open"].values
    keep = [k for k, t in enumerate(T) if pd.Timestamp(a, tz="UTC") <= ts[t[0]] <= pd.Timestamp(b, tz="UTC") + pd.Timedelta(days=1)]
    Ts = [T[k] for k in keep]
    if len(Ts) < 5: return {"n": len(Ts)}
    e = np.array([t[0] for t in Ts]); x = np.array([t[1] for t in Ts]); s = np.array([t[2] for t in Ts])
    g = gross_bps(o, e, x, s); net = g - COST
    days = (pd.Timestamp(b) - pd.Timestamp(a)).days + 1; tpd = len(Ts) / days
    ctrl = control(o, Ts, len(o))
    # daily P&L (unit notional) assigned to exit date; cash when flat
    pnl = pd.Series(net, index=ts[x].tz_convert("UTC").normalize()).groupby(level=0).sum()
    alldays = pd.date_range(a, b, tz="UTC"); pnl = pnl.reindex(alldays, fill_value=0.0)
    sharpe = float(pnl.mean() / pnl.std() * np.sqrt(365)) if pnl.std() > 0 else None
    q = pnl.groupby(pnl.index.to_period("Q")).sum()
    out = {"n": len(Ts), "trades_per_day": round(tpd, 3), "gross_mean_bps": float(g.mean()),
           "net_mean_bps_taker": float(net.mean()), "net_ci98.33": block_ci(net, tpd),
           "net_mean_bps_stress40": float(g.mean() - STRESS), "net_mean_bps_maker4_UPPER_BOUND": float(g.mean() - MAKER),
           "control_gross_p98.33": float(np.quantile(ctrl, 1 - ALPHA / 2)), "control_gross_mean": float(ctrl.mean()),
           "beats_control_p98.33": bool(g.mean() > np.quantile(ctrl, 1 - ALPHA / 2)),
           "uncond_long_gross_mean_bps": float(gross_bps(o, e, x, np.ones_like(s)).mean()),
           "hit_rate_gross": float((g > 0).mean()), "net_sharpe_daily_ann": sharpe,
           "quarters_positive": f"{int((q > 0).sum())}/{len(q)}"}
    if tiers is not None:
        t = np.array(tiers)[keep]; out["by_vol_tier"] = {}
        for lab in ("low", "mid", "top"):
            m = t == lab
            out["by_vol_tier"][lab] = {"n": int(m.sum()), "gross_mean_bps": float(g[m].mean()) if m.sum() else None,
                                       "net_mean_bps_taker": float(net[m].mean()) if m.sum() else None}
    return out


res = {"spec": "P1 in LEDGER.md", "costs_bps_roundtrip": {"taker": COST, "stress": STRESS, "maker_upper_bound": MAKER}}
for sym in ("BTCUSDT", "ETHUSDT"):
    df = load(sym); o = df["open"].values; c = df["close"].values
    r = {}
    hr = np.log(df["open"].resample("1h").first()).diff().dropna()
    r["measured_hourly_return_std_bps"] = float(hr.std() * 1e4)
    for nm, T, tiers in (("C0", trades_c0(o, c), None),):
        r[nm] = {h: stats(nm, T, df, h) for h in "AB"}
    T1, rf, rl = trades_c1(df)
    r["C1"] = {h: stats("C1", T1, df, h) for h in "AB"}
    dts = pd.date_range(df.index[0].normalize(), df.index[-1].normalize() - pd.Timedelta(days=1))
    dts = dts[: len(rf)] if len(dts) >= len(rf) else dts
    for h in "AB":
        a, b = SPLITS[h]
        m = np.array([(pd.Timestamp(a) <= d.tz_localize(None) <= pd.Timestamp(b)) for d in dts[: len(rf)]])
        bb, tt = nw_t(rf[: len(m)][m], rl[: len(m)][m]); r["C1"][h]["regression_b"] = bb; r["C1"][h]["regression_NW_t"] = tt
    T6, tr6 = trades_c6(o, c)
    r["C6"] = {h: stats("C6", T6, df, h, tiers=tr6) for h in "AB"}
    r["C2"] = {h: stats("C2", trades_c2(df, sym), df, h) for h in "AB"}
    res[sym] = r
json.dump(res, open(OUT, "w"), indent=1)
print(json.dumps(res, indent=1))
