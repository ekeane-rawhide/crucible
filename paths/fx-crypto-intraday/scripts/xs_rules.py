"""Cross-sectional rules, signals only. Crypto: hourly panel. FX: 1m mid files, 7 currencies vs USD.
Weights are market-neutral, gross exposure 1 (0.5 long, 0.5 short)."""
import numpy as np, pandas as pd
FXP = {"EURUSD": 1, "GBPUSD": 1, "USDJPY": -1, "AUDUSD": 1, "NZDUSD": 1, "USDCAD": -1, "USDCHF": -1}   # +1: quoted as foreign/USD
PIPSZ = {"USDJPY": 1e-2}; COST_PIPS = {"EURUSD": 1.0, "GBPUSD": 1.5, "USDJPY": 1.0, "AUDUSD": 1.2, "NZDUSD": 1.5, "USDCAD": 1.5, "USDCHF": 1.5}

def load_panel(D):
    r = lambda n: pd.read_csv(f"{D}/panel_{n}.csv", parse_dates=["ts"]).set_index("ts")
    return r("open"), r("close"), r("qav")

def crypto_periods(D, lookback, hold, start, end, topn=20, k=4, sign=-1):
    """sign=-1: reversal (long losers, short winners); +1: momentum. Returns list of dicts per decision time:
    t, weights(dict sym->w), realised hold return per sym (for gross/oracle/control)."""
    op, cl, qv = load_panel(D)
    opf = op.ffill(limit=24); vol30 = qv.rolling(720, min_periods=600).sum().shift(1)   # volume known through t-1
    idx = op.index; out = []
    t0, t1 = pd.Timestamp(start, tz="UTC"), pd.Timestamp(end, tz="UTC")
    for t in idx[(idx >= t0) & (idx <= t1) & (idx.hour % hold == 0)]:
        i = idx.get_loc(t)
        if i < lookback or i + hold >= len(idx): continue
        uni = vol30.iloc[i].dropna().nlargest(topn).index
        p0 = op.iloc[i - lookback][uni]; p1 = cl.iloc[i - 1][uni]; pe = op.iloc[i][uni]; px = opf.iloc[i + hold][uni]
        ok = p0.notna() & p1.notna() & pe.notna()
        uni = uni[ok.values]
        if len(uni) < 2 * k + 2: continue
        sig = (p1[uni] / p0[uni] - 1)
        order = sig.sort_values(); lo, hi = list(order.index[:k]), list(order.index[-k:])
        longs, shorts = (lo, hi) if sign < 0 else (hi, lo)
        w = {s: 0.5 / k for s in longs}; w.update({s: -0.5 / k for s in shorts})
        ret = (px[uni].fillna(pe[uni]) / pe[uni] - 1)           # missing exit price -> flat at entry (ffilled up to 24h)
        out.append({"t": t, "w": w, "ret": ret.to_dict(), "uni": list(uni)})
    return out

def fx_periods(D, start, end, k=2, sign=+1):
    """Each business day: rank 7 currencies by 00:00->07:00 return vs USD; hold 07:00->12:00. sign=+1 momentum."""
    mids = {p: pd.read_csv(f"{D}/{p}_1m_mid.csv", parse_dates=["ts"]).set_index("ts") for p in FXP}
    days = pd.bdate_range(start, end, tz="UTC"); out = []
    for d in days:
        t0, t7, t12 = d, d + pd.Timedelta(hours=7), d + pd.Timedelta(hours=12)
        sig, ret, cst = {}, {}, {}
        for p, sgn in FXP.items():
            o = mids[p]["open"]
            if t0 in o.index and t7 in o.index and t12 in o.index:
                sig[p] = sgn * (o[t7] / o[t0] - 1); ret[p] = sgn * (o[t12] / o[t7] - 1)
                cst[p] = COST_PIPS[p] * PIPSZ.get(p, 1e-4) / o[t7] * 1e4
        if len(sig) < 2 * k + 1: continue
        order = pd.Series(sig).sort_values(); lo, hi = list(order.index[:k]), list(order.index[-k:])
        longs, shorts = (hi, lo) if sign > 0 else (lo, hi)
        w = {s: 0.5 / k for s in longs}; w.update({s: -0.5 / k for s in shorts})
        out.append({"t": d, "w": w, "ret": ret, "cost_bps": cst, "uni": list(sig)})
    return out
