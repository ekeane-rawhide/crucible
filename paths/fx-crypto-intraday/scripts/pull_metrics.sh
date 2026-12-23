#!/bin/bash
# usage: pull_metrics.sh OUTDIR  (BTCUSDT USD-M futures daily metrics 2021-12-01..2026-11-30)
out=$1; mkdir -p "$out"
python3 -I - <<'PY' | xargs -P 6 -I{} bash -c 'f='"$out"'/BTCUSDT-metrics-{}.zip; [ -s "$f" ] || curl -s -m 60 -f -o "$f" "https://data.binance.vision/data/futures/um/daily/metrics/BTCUSDT/BTCUSDT-metrics-{}.zip" || { rm -f "$f"; echo FAIL {}; }'
import pandas as pd
for d in pd.date_range("2021-12-01","2026-11-30"): print(d.strftime("%Y-%m-%d"))
PY
ls "$out" | wc -l
