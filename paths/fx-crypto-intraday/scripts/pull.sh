#!/bin/bash
# usage: pull.sh OUTDIR
out=$1; mkdir -p "$out/raw"
base=https://data.binance.vision/data
for sym in BTCUSDT ETHUSDT; do
  for y in 2022 2023 2024 2025 2026; do for m in 01 02 03 04 05 06 07 08 09 10 11 12; do
    ym=$y-$m; [[ $ym > 2026-11 ]] && continue
    f=$out/raw/spot-$sym-5m-$ym.zip
    [ -s "$f" ] || curl -s -m 60 -f -o "$f" "$base/spot/monthly/klines/$sym/5m/$sym-5m-$ym.zip" || rm -f "$f"
  done; done
done
for sym in BTCUSDT ETHUSDT; do
  for y in 2022 2023 2024 2025 2026; do for m in 01 02 03 04 05 06 07 08 09 10 11 12; do
    ym=$y-$m; [[ $ym > 2026-11 ]] && continue
    f=$out/raw/fund-$sym-$ym.zip
    [ -s "$f" ] || curl -s -m 60 -f -o "$f" "$base/futures/um/monthly/fundingRate/$sym/$sym-fundingRate-$ym.zip" || rm -f "$f"
  done; done
done
ls "$out/raw" | sed 's/-[0-9-]*\.zip//' | sort | uniq -c
