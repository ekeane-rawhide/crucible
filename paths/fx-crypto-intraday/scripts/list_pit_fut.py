"""Enumerate USD-M perpetual USDT symbols in the archive and months of 1h klines and funding rates."""
import re, json, urllib.request, urllib.parse
B = "https://s3-ap-northeast-1.amazonaws.com/data.binance.vision"
import time
def get(prefix, marker=""):
    q = urllib.parse.urlencode({"delimiter": "/", "prefix": prefix, "max-keys": 1000, "marker": marker})
    for a in range(6):
        try: return urllib.request.urlopen(f"{B}?{q}", timeout=60).read().decode()
        except Exception: time.sleep(2 + 2 * a)
    raise RuntimeError("listing failed " + prefix)
syms, marker = [], ""
while True:
    x = get("data/futures/um/monthly/klines/", marker)
    syms += re.findall(r"<Prefix>data/futures/um/monthly/klines/([^/]+)/</Prefix>", x)
    if "<IsTruncated>true" not in x: break
    marker = re.search(r"<NextMarker>([^<]*)</NextMarker>", x).group(1)
usdt = sorted(s for s in set(syms) if s.endswith("USDT"))
print("um prefixes", len(syms), "USDT perps", len(usdt))
out = {}
for s in usdt:
    k = sorted(set(re.findall(rf"{s}-1h-(\d{{4}}-\d{{2}})\.zip<", get(f"data/futures/um/monthly/klines/{s}/1h/"))))
    f = sorted(set(re.findall(rf"{s}-fundingRate-(\d{{4}}-\d{{2}})\.zip<", get(f"data/futures/um/monthly/fundingRate/{s}/"))))
    out[s] = {"klines": k, "funding": f}
json.dump(out, open("data/pit/months_fut.json", "w"))
nk = sum(len([m for m in v["klines"] if "2021-01" <= m <= "2025-12"]) for v in out.values())
nf = sum(len([m for m in v["funding"] if "2021-01" <= m <= "2025-12"]) for v in out.values())
first = sorted((v["klines"][0], s) for s, v in out.items() if v["klines"])
print("kline files 2021-2025:", nk, "funding files:", nf, "| earliest listings:", first[:3], "latest:", first[-2:])
