import sys, zipfile, glob, io, csv, os
import pandas as pd
d = sys.argv[1]
cols = ["open_time","open","high","low","close","volume","close_time","qav","trades","tbbav","tbqav","ig"]
for sym in ["BTCUSDT","ETHUSDT"]:
    parts=[]
    for f in sorted(glob.glob(f"{d}/raw/spot-{sym}-5m-*.zip")):
        with zipfile.ZipFile(f) as z:
            for n in z.namelist():
                df = pd.read_csv(z.open(n), header=None, names=cols)
                parts.append(df)
    df = pd.concat(parts, ignore_index=True)
    t = df.open_time.astype("int64")
    # spot files switch to microseconds from 2025; normalise
    unit_us = t > 10**14
    print(sym, "microsecond rows:", int(unit_us.sum()), "ms rows:", int((~unit_us).sum()))
    t = t.where(~unit_us, t//1000)
    df["ts"] = pd.to_datetime(t, unit="ms", utc=True)
    df = df.sort_values("ts")
    dup = int(df.ts.duplicated().sum()); df = df.drop_duplicates("ts")
    full = pd.date_range(df.ts.min(), df.ts.max(), freq="5min")
    miss = len(full) - len(df)
    print(sym, df.ts.min(), df.ts.max(), "rows", len(df), "dups", dup, "missing bars", miss)
    bad = int(((df.high<df.low)|(df.close>df.high)|(df.close<df.low)|(df.open<=0)).sum())
    print(sym, "bad OHLC rows", bad, "close range", df.close.min(), df.close.max())
    df[["ts","open","high","low","close","volume","trades"]].to_csv(f"{d}/{sym}_5m.csv", index=False)
    parts=[]
    for f in sorted(glob.glob(f"{d}/raw/fund-{sym}-*.zip")):
        with zipfile.ZipFile(f) as z:
            for n in z.namelist():
                parts.append(pd.read_csv(z.open(n)))
    fd = pd.concat(parts, ignore_index=True)
    print(sym, "funding cols", list(fd.columns), "rows", len(fd))
    fd.to_csv(f"{d}/{sym}_funding.csv", index=False)
    print(fd.head(2).to_string()); print(fd.tail(2).to_string())
