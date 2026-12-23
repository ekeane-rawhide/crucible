import sys, glob, zipfile, re, os
import pandas as pd
d = sys.argv[1]
cols = ["open_time","open","high","low","close","volume","close_time","qav","trades","tbbav","tbqav","ig"]
frames = {}
for s in sorted({os.path.basename(f).split("-")[0] for f in glob.glob(f"{d}/dev/*.zip")}):
    parts = []
    for f in sorted(glob.glob(f"{d}/dev/{s}-*.zip")):
        with zipfile.ZipFile(f) as z:
            for n in z.namelist(): parts.append(pd.read_csv(z.open(n), header=None, names=cols, usecols=range(12)))
    df = pd.concat(parts, ignore_index=True); t = df.open_time.astype("int64"); t = t.where(t < 10**14, t // 1000)
    df["ts"] = pd.to_datetime(t, unit="ms", utc=True); df = df.drop_duplicates("ts").set_index("ts").sort_index()
    frames[s] = df[["open", "close", "qav"]]
op = pd.concat({s: f["open"] for s, f in frames.items()}, axis=1)
cl = pd.concat({s: f["close"] for s, f in frames.items()}, axis=1)
qv = pd.concat({s: f["qav"] for s, f in frames.items()}, axis=1)
for nm, x in (("open", op), ("close", cl), ("qav", qv)): x.to_csv(f"{d}/panel_{nm}.csv")
print("symbols", len(frames), "hours", len(op), op.index.min(), op.index.max())
cnt = cl.notna().groupby(cl.index.year).sum().T
print(cnt.to_string())
