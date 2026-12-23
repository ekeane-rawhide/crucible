#!/bin/bash
# usage: pull1m.sh OUTDIR  (BTCUSDT spot 1m monthly klines, 2021-12..2026-11)
out=$1; mkdir -p "$out"
for ym in 2021-12 $(for y in 2022 2023 2024 2025 2026; do for m in 01 02 03 04 05 06 07 08 09 10 11 12; do [[ $y-$m > 2026-11 ]] || echo $y-$m; done; done); do
  f=$out/BTCUSDT-1m-$ym.zip
  [ -s "$f" ] || curl -s -m 90 -f -o "$f" "https://data.binance.vision/data/spot/monthly/klines/BTCUSDT/1m/BTCUSDT-1m-$ym.zip" || { rm -f "$f"; echo "FAIL $ym"; }
done; ls "$out" | wc -l
