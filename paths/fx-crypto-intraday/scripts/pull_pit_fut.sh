#!/bin/bash
# usage: pull_pit_fut.sh -- USD-M perp 1h klines and funding rates, 2021-01..2025-12, from data/pit/months_fut.json (dev only)
python3 -I - <<'PY' | xargs -P 6 -L 1 bash -c 'k=$0; s=$1; m=$2; if [ $k = k ]; then f=data/pit/fut_k/$s-$m.zip; u=https://data.binance.vision/data/futures/um/monthly/klines/$s/1h/$s-1h-$m.zip; else f=data/pit/fut_f/$s-$m.zip; u=https://data.binance.vision/data/futures/um/monthly/fundingRate/$s/$s-fundingRate-$m.zip; fi; [ -s "$f" ] || curl -s -m 60 -f -o "$f" "$u" || rm -f "$f"'
import json
for s, v in json.load(open("data/pit/months_fut.json")).items():
    for m in v["klines"]:
        if "2021-01" <= m <= "2025-12": print("k", s, m)
    for m in v["funding"]:
        if "2021-01" <= m <= "2025-12": print("f", s, m)
PY
echo done k $(ls data/pit/fut_k | wc -l) f $(ls data/pit/fut_f | wc -l)
