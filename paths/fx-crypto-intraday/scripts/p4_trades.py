"""Trade generators for P4 (J1, J2, J3). Signals only; no outcomes computed here.
Metrics (open interest, top-trader ratio) are made available 5 minutes AFTER their create_time (conservative lag)."""
import glob, zipfile
import numpy as np, pandas as pd
import p3_trades as base

def load_all(D):
    df = base.load(D)
    fl = pd.read_csv(f"{D}/BTCUSDT_1m_flow.csv", parse_dates=["ts"]).set_index("ts").reindex(df.index)
    df["vol"] = fl["volume"].fillna(0.0); df["tbb"] = fl["tbbav"].fillna(0.0)
    parts = []
    for f in sorted(glob.glob(f"{D}/raw_metrics/*.zip")):
        with zipfile.ZipFile(f) as z:
            for n in z.namelist(): parts.append(pd.read_csv(z.open(n)))
    m = pd.concat(parts, ignore_index=True)
    m["t"] = pd.to_datetime(m["create_time"], utc=True) + pd.Timedelta(minutes=5)   # availability lag
    m = m.sort_values("t").drop_duplicates("t").set_index("t")
    m = m[["sum_open_interest", "count_toptrader_long_short_ratio"]].astype(float)
    m = m.reindex(df.index.union(m.index)).ffill(limit=15).reindex(df.index)
    df["oi"] = m["sum_open_interest"]; df["top"] = m["count_toptrader_long_short_ratio"]
    return df

def _z(x, w):  # trailing z-score, current point excluded
    s = pd.Series(x); mu = s.shift(1).rolling(w, min_periods=w).mean(); sd = s.shift(1).rolling(w, min_periods=w).std()
    return ((s - mu) / sd).values

def j1(df):  # hourly taker-flow imbalance extreme -> trade with it, hold 60 bars
    n = len(df); c = df["close"].values; cv = np.cumsum(df["vol"].values); cb = np.cumsum(df["tbb"].values)
    idx = np.where((df.index.minute == 0) & (np.arange(n) >= 61) & (np.arange(n) + 61 < n))[0]
    V = cv[idx - 1] - cv[idx - 61]; B = cb[idx - 1] - cb[idx - 61]
    imb = np.where(V > 0, 2 * B / np.where(V > 0, V, 1) - 1, np.nan); z = _z(imb, 720)
    return [(int(i), int(i) + 60, int(np.sign(imb[k]))) for k, i in enumerate(idx) if np.isfinite(z[k]) and abs(z[k]) > 2 and imb[k] != 0]

def j2(df):  # OI flush + large 1h price move (liquidation-style cascade) -> fade the price move, hold 240 bars
    n = len(df); c = df["close"].values; oi = df["oi"].values
    idx = np.where((df.index.minute == 0) & (np.arange(n) >= 61) & (np.arange(n) + 241 < n))[0]
    oic = oi[idx] / oi[idx - 60] - 1; r1 = c[idx - 1] / c[idx - 61] - 1
    zo = _z(oic, 720); sr = pd.Series(r1).shift(1).rolling(720, min_periods=720).std().values
    T = []; free = 0
    for k, i in enumerate(idx):
        if i < free or not (np.isfinite(zo[k]) and np.isfinite(sr[k])): continue
        if zo[k] < -2 and abs(r1[k]) > 2 * sr[k]:
            T.append((int(i), int(i) + 240, -1 if r1[k] > 0 else 1)); free = int(i) + 240
    return T

def j3(df):  # top-trader long/short ratio extreme at 4h boundaries -> fade the crowd, hold 240 bars
    n = len(df); top = df["top"].values
    idx = np.where((df.index.minute == 0) & (df.index.hour % 4 == 0) & (np.arange(n) + 241 < n))[0]
    z = _z(top[idx], 180)
    return [(int(i), int(i) + 240, -1 if z[k] > 0 else 1) for k, i in enumerate(idx) if np.isfinite(z[k]) and abs(z[k]) > 2]
