#!/bin/bash
out=$1; mkdir -p "$out/dev" "$out/sealed"
for p in AUDUSD NZDUSD USDCAD USDCHF; do for y in 2021 2022 2023 2024 2025 2026; do for w in $(seq 1 53); do echo "$p $y $w"; done; done; done | \
xargs -P 4 -L 1 bash -c 'p=$0; y=$1; w=$2; d='"$out"'/dev; [ $y = 2026 ] && d='"$out"'/sealed; f=$d/$p-$y-$w.csv.gz; [ -s "$f" ] || curl -s -m 60 -f -o "$f" "https://candledata.fxcorporate.com/m1/$p/$y/$w.csv.gz" || rm -f "$f"'
for p in AUDUSD NZDUSD USDCAD USDCHF; do echo $p dev $(ls $out/dev | grep -c ^$p-); done
