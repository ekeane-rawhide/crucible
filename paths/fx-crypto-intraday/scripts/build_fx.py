import sys, glob, gzip, re
import pandas as pd
d = sys.argv[1]
for p in (sys.argv[2:] or ["EURUSD", "GBPUSD", "USDJPY"]):
    parts = []
    for f in sorted(glob.glob(f"{d}/dev/{p}-*.csv.gz")):
        df = pd.read_csv(gzip.open(f, "rt"))
        parts.append(df)
    df = pd.concat(parts, ignore_index=True)
    df["ts"] = pd.to_datetime(df["DateTime"], format="%m/%d/%Y %H:%M:%S.%f", utc=True)
    df = df.sort_values("ts").drop_duplicates("ts").set_index("ts")
    out = pd.DataFrame({"open": (df.BidOpen + df.AskOpen) / 2, "high": (df.BidHigh + df.AskHigh) / 2, "low": (df.BidLow + df.AskLow) / 2,
                        "close": (df.BidClose + df.AskClose) / 2, "spread": df.AskClose - df.BidClose})
    out.to_csv(f"{d}/{p}_1m_mid.csv")
    wk = out.index.dayofweek; hr = out.index.hour
    gaps = out.index.to_series().diff()
    big = gaps[gaps > pd.Timedelta(hours=40)]
    print(p, "rows", len(out), out.index.min(), out.index.max())
    print("  weekday counts (Mon=0):", dict(pd.Series(wk).value_counts().sort_index()))
    print("  Friday last bar hours:", sorted(set(out[out.index.dayofweek == 4].index.hour))[-3:], " Sunday first bar hours:", sorted(set(out[out.index.dayofweek == 6].index.hour))[:3])
    print("  gaps >40h (missing weeks):", len(big), [str(i.date()) for i in big.index[:12]])
    pip = 0.01 if p.endswith("JPY") else 0.0001
    print("  median spread (pips) %.2f  mean %.2f  p90 %.2f" % ((out.spread / pip).median(), (out.spread / pip).mean(), (out.spread / pip).quantile(0.9)))
