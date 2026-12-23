"""Build hourly panels (float32) for all USD-M USDT perps, 2021-01..2025-12, plus 8h funding panel.
Outputs data/pit/panel.npz with open, close, qav (hours x symbols), funding (hours x symbols; value at funding hour, NaN elsewhere)."""
import glob, os, zipfile
import numpy as np, pandas as pd
D = "data/pit"
idx = pd.date_range("2021-01-01", "2025-12-31 23:00", freq="1h", tz="UTC"); pos = {t: i for i, t in enumerate(idx)}
syms = sorted({os.path.basename(f).rsplit("-", 2)[0] for f in glob.glob(f"{D}/fut_k/*.zip")})
H, S = len(idx), len(syms)
op = np.full((H, S), np.nan, np.float32); cl = op.copy(); qv = op.copy(); fr = op.copy()
cols = ["open_time", "open", "high", "low", "close", "volume", "close_time", "qav", "trades", "tb", "tq", "ig"]
for j, s in enumerate(syms):
    for f in sorted(glob.glob(f"{D}/fut_k/{s}-*.zip")):
        with zipfile.ZipFile(f) as z:
            df = pd.read_csv(z.open(z.namelist()[0]))
        if df.columns[0] != "open_time": df = pd.read_csv(zipfile.ZipFile(f).open(zipfile.ZipFile(f).namelist()[0]), header=None, names=cols)
        t = df["open_time"].astype("int64"); t = t.where(t < 10**14, t // 1000)
        ts = pd.to_datetime(t, unit="ms", utc=True)
        for k, (a, b, c, q) in enumerate(zip(df["open"], df["close"], df["volume"], df["quote_volume"] if "quote_volume" in df else df["qav"])):
            i = pos.get(ts.iloc[k])
            if i is not None: op[i, j] = a; cl[i, j] = b; qv[i, j] = q
    for f in sorted(glob.glob(f"{D}/fut_f/{s}-*.zip")):
        with zipfile.ZipFile(f) as z:
            df = pd.read_csv(z.open(z.namelist()[0]))
        t = pd.to_datetime(df["calc_time"].astype("int64"), unit="ms", utc=True).dt.round("1h")
        for ti, v in zip(t, df["last_funding_rate"]):
            i = pos.get(ti)
            if i is not None: fr[i, j] = v
np.savez_compressed(f"{D}/panel.npz", open=op, close=cl, qav=qv, funding=fr, syms=np.array(syms), idx=idx.asi8)
print("symbols", S, "hours", H, "valid price cells %.1f%%" % (100 * np.isfinite(cl).mean()), "funding cells", int(np.isfinite(fr).sum()))
