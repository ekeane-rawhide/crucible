#!/bin/bash
# usage: pull_fx.sh OUTDIR  -- FXCM public weekly 1-minute candle archive (bid+ask). 2021-2025 -> dev, 2026 -> sealed
out=$1; mkdir -p "$out/dev" "$out/sealed"
for p in EURUSD GBPUSD USDJPY; do for y in 2021 2022 2023 2024 2025 2026; do for w in $(seq 1 53); do echo "$p $y $w"; done; done; done | \
xargs -P 6 -L 1 bash -c 'p=$0; y=$1; w=$2; d='"$out"'/dev; [ $y = 2026 ] && d='"$out"'/sealed; f=$d/$p-$y-$w.csv.gz; [ -s "$f" ] || curl -s -m 60 -f -o "$f" "https://candledata.fxcorporate.com/m1/$p/$y/$w.csv.gz" || rm -f "$f"'
for p in EURUSD GBPUSD USDJPY; do echo $p dev $(ls $out/dev | grep -c ^$p-) sealed $(ls $out/sealed | grep -c ^$p-); done
