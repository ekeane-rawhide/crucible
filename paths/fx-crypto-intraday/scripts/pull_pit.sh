#!/bin/bash
# usage: pull_pit.sh OUTDIR -- all USDT spot 1h monthly klines 2021-01..2025-12 listed in data/pit/months.json (dev only; 2026 is NOT pulled)
out=$1; mkdir -p "$out/dev"
python3 -I - <<'PY' | xargs -P 8 -L 1 bash -c 'f='"$out"'/dev/$0-$1.zip; [ -s "$f" ] || curl -s -m 60 -f -o "$f" "https://data.binance.vision/data/spot/monthly/klines/$0/1h/$0-1h-$1.zip" || rm -f "$f"'
import json
for s, ms in json.load(open("data/pit/months.json")).items():
    for m in ms:
        if "2021-01" <= m <= "2025-12": print(s, m)
PY
ls "$out/dev" | wc -l
