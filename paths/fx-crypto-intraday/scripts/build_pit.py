"""Build hourly float32 panels for all USD-M USDT perps, 2021-01..2025-12, plus the funding rate at its settlement hour.
Output data/pit/panel.npz: open, close, qav, funding (hours x symbols), syms, idx (ns). Vectorised."""
import glob, os, zipfile, io
import numpy as np, pandas as pd
D = "data/pit"
idx = pd.date_range("2021-01-01", "2025-12-31 23:00", freq="1h", tz="UTC"); t0 = int(idx[0].timestamp() * 1000); H = len(idx)
syms = sorted({os.path.basename(f).rsplit("-", 2)[0] for f in glob.glob(f"{D}/fut_k/*.zip")})
S = len(syms); op = np.full((H, S), np.nan, np.float32); cl = op.copy(); qv = op.copy(); fr = op.copy()
def rd(f):
    with zipfile.ZipFile(f) as z: raw = z.open(z.namelist()[0]).read().decode()
    df = pd.read_csv(io.StringIO(raw), header=None, dtype=str)
    return df[pd.to_numeric(df[0], errors="coerce").notna()].reset_index(drop=True)
for j, s in enumerate(syms):
    for f in sorted(glob.glob(f"{D}/fut_k/{s}-*.zip")):
        df = rd(f); t = df[0].astype("int64").values; t = np.where(t > 10**14, t // 1000, t)
        i = (t - t0) // 3_600_000; m = (i >= 0) & (i < H) & ((t - t0) % 3_600_000 == 0)
        op[i[m], j] = df[1].astype(float).values[m]; cl[i[m], j] = df[4].astype(float).values[m]; qv[i[m], j] = df[7].astype(float).values[m]
    for f in sorted(glob.glob(f"{D}/fut_f/{s}-*.zip")):
        df = rd(f); t = df[0].astype("int64").values; i = np.rint((t - t0) / 3_600_000).astype(int); m = (i >= 0) & (i < H)
        fr[i[m], j] = df[2].astype(float).values[m]
np.savez_compressed(f"{D}/panel.npz", open=op, close=cl, qav=qv, funding=fr, syms=np.array(syms), idx=idx.asi8)
print("symbols", S, "hours", H, "valid price cells %.1f%%" % (100 * np.isfinite(cl).mean()), "funding cells", int(np.isfinite(fr).sum()))
v = np.isfinite(cl).sum(1); print("symbols live at 2021-02-01: %d, 2023-01-01: %d, 2025-06-01: %d" % (v[idx.get_loc(pd.Timestamp('2021-02-01', tz='UTC'))], v[idx.get_loc(pd.Timestamp('2023-01-01', tz='UTC'))], v[idx.get_loc(pd.Timestamp('2025-06-01', tz='UTC'))]))
