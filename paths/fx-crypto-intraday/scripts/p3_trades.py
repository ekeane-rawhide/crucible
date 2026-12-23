"""Trade generators for P3 (H1, H4, H7). Shared by oracle-ceiling script and run_p3.py. No outcomes computed here."""
import numpy as np, pandas as pd
def load(D):
    df = pd.read_csv(f"{D}/BTCUSDT_1m.csv", parse_dates=["ts"]).set_index("ts")
    df = df.reindex(pd.date_range(df.index.min(), df.index.max(), freq="1min"))
    df["close"] = df["close"].ffill()
    for c in ("open", "high", "low"): df[c] = df[c].fillna(df["close"])
    return df
def h1(df):  # 4h time-series momentum at 00/04/08/12/16/20 UTC, hold 240 bars
    c = df["close"].values; n = len(c); ts = df.index; T = []
    for i in np.where((ts.minute == 0) & (ts.hour % 4 == 0))[0]:
        if i >= 240 and i + 240 < n:
            s = np.sign(c[i - 1] / c[i - 240] - 1)
            if s != 0: T.append((i, i + 240, int(s)))
    return T
def h4(df):  # close breaks prior-1440-bar high/low (excluding current) -> trade with it, hold 240 bars, one position at a time
    c = df["close"].values; n = len(c)
    hi = df["high"].shift(1).rolling(1440, min_periods=1440).max().values; lo = df["low"].shift(1).rolling(1440, min_periods=1440).min().values
    T = []; free = 0
    for i in np.where(np.isfinite(hi) & ((c > hi) | (c < lo)))[0]:
        if i < free or i + 1 + 240 >= n: continue
        T.append((i + 1, i + 241, 1 if c[i] > hi[i] else -1)); free = i + 241
    return T
def h7(df):  # sign of 14:00->14:30 UTC return, trade 14:30 open -> 20:00 open
    o = df["open"].values; ts = df.index; n = len(o); T = []
    for i in np.where((ts.hour == 14) & (ts.minute == 0))[0]:
        if i + 360 < n:
            s = np.sign(o[i + 30] / o[i] - 1)
            if s != 0: T.append((i + 30, i + 360, int(s)))
    return T
