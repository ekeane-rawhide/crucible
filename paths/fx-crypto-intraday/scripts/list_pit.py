"""Enumerate every spot USDT pair in the Binance public archive and the months its 1h klines exist (point-in-time listing)."""
import re, sys, json, urllib.request, urllib.parse
B = "https://s3-ap-northeast-1.amazonaws.com/data.binance.vision"
def get(prefix, marker=""):
    q = urllib.parse.urlencode({"delimiter": "/", "prefix": prefix, "max-keys": 1000, "marker": marker})
    return urllib.request.urlopen(f"{B}?{q}", timeout=60).read().decode()
syms, marker = [], ""
while True:
    x = get("data/spot/monthly/klines/", marker)
    syms += re.findall(r"<Prefix>data/spot/monthly/klines/([^/]+)/</Prefix>", x)
    if "<IsTruncated>true" not in x: break
    marker = re.search(r"<NextMarker>([^<]*)</NextMarker>", x).group(1)
usdt = sorted({s for s in syms if s.endswith("USDT") and not re.search(r"(UP|DOWN|BULL|BEAR)USDT$", s)})
print("all prefixes", len(syms), "USDT (ex leveraged tokens)", len(usdt))
months = {}
for i, s in enumerate(usdt):
    x = get(f"data/spot/monthly/klines/{s}/1h/")
    ms = sorted(set(re.findall(rf"{s}-1h-(\d{{4}}-\d{{2}})\.zip<", x)))
    months[s] = ms
json.dump(months, open("data/pit/months.json", "w"))
tot = sum(len([m for m in v if "2021-01" <= m <= "2025-12"]) for v in months.values())
print("symbols with 1h data", sum(1 for v in months.values() if v), "files in 2021-01..2025-12:", tot)
