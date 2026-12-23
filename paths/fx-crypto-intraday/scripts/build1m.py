import sys, zipfile, glob
import pandas as pd
d = sys.argv[1]
cols = ["open_time","open","high","low","close","volume","close_time","qav","trades","tbbav","tbqav","ig"]
def read(files):
    parts=[]
    for f in sorted(files):
        with zipfile.ZipFile(f) as z:
            for n in z.namelist(): parts.append(pd.read_csv(z.open(n), header=None, names=cols))
    df = pd.concat(parts, ignore_index=True); t = df.open_time.astype("int64"); t = t.where(t < 10**14, t//1000)
    df["ts"] = pd.to_datetime(t, unit="ms", utc=True); df = df.sort_values("ts").drop_duplicates("ts")
    return df[["ts","open","high","low","close","volume","trades"]]
a = read(glob.glob(f"{d}/raw1m/BTCUSDT-1m-*.zip")); a.to_csv(f"{d}/BTCUSDT_1m.csv", index=False)
full = pd.date_range(a.ts.min(), a.ts.max(), freq="1min")
print("1m rows", len(a), a.ts.min(), a.ts.max(), "missing", len(full)-len(a))
