import sys, zipfile, io, os, subprocess
import pandas as pd
out = sys.argv[1]; sym = sys.argv[2]; days = pd.date_range(sys.argv[3], sys.argv[4]).strftime("%Y-%m-%d")
os.makedirs(out, exist_ok=True)
for d in days:
    dest = f"{out}/{sym}_1s_{d}.csv"
    if os.path.exists(dest): continue
    z = f"/tmp/claude-0/s/477840459867/scratchpad/{sym}-{d}.zip"
    url = f"https://data.binance.vision/data/spot/daily/aggTrades/{sym}/{sym}-aggTrades-{d}.zip"
    r = subprocess.run(["curl","-s","-m","120","-f","-o",z,url])
    if r.returncode: print("FAIL", d, r.returncode); continue
    with zipfile.ZipFile(z) as zf:
        df = pd.read_csv(zf.open(zf.namelist()[0]), header=None,
            names=["id","price","qty","first","last","ts","maker","best"])
    os.remove(z)
    t = df.ts.astype("int64"); t = t.where(t < 10**14, t//1000)
    df["sec"] = t//1000
    df["signed"] = df.qty.where(~df.maker, -df.qty)   # maker=True means seller aggressor
    g = df.groupby("sec").agg(open=("price","first"),high=("price","max"),low=("price","min"),
        close=("price","last"),vol=("qty","sum"),signed=("signed","sum"),n=("id","size"))
    g.to_csv(dest); print("ok", d, len(df), "trades ->", len(g), "sec bars")
