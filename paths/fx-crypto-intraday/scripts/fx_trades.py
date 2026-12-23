"""FX trade generators (signals only, no outcomes). Fixed UTC clock (London DST shifts the real open by 1h: disclosed, not corrected)."""
import numpy as np, pandas as pd
PIP = {"EURUSD": 1e-4, "GBPUSD": 1e-4, "USDJPY": 1e-2}
COST_PIPS = {"EURUSD": 1.0, "GBPUSD": 1.5, "USDJPY": 1.0}   # standard retail-average round-trip spread, primary cost

def load(D, pair, end="2025-12-31 23:59"):
    df = pd.read_csv(f"{D}/{pair}_1m_mid.csv", parse_dates=["ts"]).set_index("ts")
    return df[df.index <= pd.Timestamp(end, tz="UTC")]

def _day_slices(df):
    for day, g in df.groupby(df.index.normalize()):
        if day.dayofweek < 5: yield day, g

def _at(g, h, m=0):
    t = g.index[0].normalize() + pd.Timedelta(hours=h, minutes=m)
    return g.index.get_indexer([t])[0] if t in g.index else -1

def trades(df, kind):
    """Returns list of (entry_ts, exit_ts, side, entry_price, exit_price). Entry at an OPEN, exit at the 12:00 UTC open."""
    T = []
    o, c, hi, lo = df["open"], df["close"], df["high"], df["low"]
    for day, g in _day_slices(df):
        i0, i7, i12 = _at(g, 0), _at(g, 7), _at(g, 12)
        if min(i0, i7, i12) < 0 or i7 - i0 < 60: continue
        go, gc, gh, gl = g["open"].values, g["close"].values, g["high"].values, g["low"].values
        if kind == "X1":   # Asian range 00:00-07:00 break after 07:00, first 1m close beyond range, enter next open, exit 12:00 open
            ah, al = gh[:i7].max(), gl[:i7].min()
            seg = gc[i7:i12]; up = np.where(seg > ah)[0]; dn = np.where(seg < al)[0]
            f_up = up[0] if len(up) else 10**9; f_dn = dn[0] if len(dn) else 10**9
            if min(f_up, f_dn) >= 10**9: continue
            k = i7 + min(f_up, f_dn) + 1
            if k >= i12: continue
            side = 1 if f_up < f_dn else -1; e = k
        elif kind == "X2":  # sign of 07:00->07:30 open-to-open return; trade 07:30 open -> 12:00 open
            e = _at(g, 7, 30)
            if e < 0 or e >= i12: continue
            r = go[e] / go[i7] - 1; side = int(r > 0) - int(r < 0)
            if side == 0: continue
        elif kind == "X3":  # fade the 00:00->07:00 Asian-session return, trade 07:00 open -> 12:00 open
            e = i7; r = go[i7] / go[i0] - 1; side = -(int(r > 0) - int(r < 0))
            if side == 0: continue
        T.append((g.index[e], g.index[i12], side, go[e], go[i12]))
    return T
