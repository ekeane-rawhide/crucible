import sys, zipfile, glob
import pandas as pd
d = sys.argv[1]
cols = ["open_time","open","high","low","close","volume","close_time","qav","trades","tbbav","tbqav","ig"]
parts=[]
for f in sorted(glob.glob(f"{d}/raw1m/BTCUSDT-1m-*.zip")):
    with zipfile.ZipFile(f) as z:
        for n in z.namelist(): parts.append(pd.read_csv(z.open(n), header=None, names=cols))
df = pd.concat(parts, ignore_index=True); t = df.open_time.astype("int64"); t = t.where(t < 10**14, t//1000)
df["ts"] = pd.to_datetime(t, unit="ms", utc=True); df = df.sort_values("ts").drop_duplicates("ts")
df[["ts","volume","tbbav","qav","tbqav","trades"]].to_csv(f"{d}/BTCUSDT_1m_flow.csv", index=False)
print("flow rows", len(df), "taker-buy share mean %.3f" % (df.tbbav.sum()/df.volume.sum()))
