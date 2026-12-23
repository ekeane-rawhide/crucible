#!/bin/bash
# usage: pull_xs.sh OUTDIR -- Binance spot 1h klines for a fixed candidate list (incl. coins that later collapsed). 2021-2025 dev, 2026 sealed.
out=$1
SYMS="BTC ETH BNB XRP ADA DOGE SOL DOT MATIC LTC LINK AVAX ATOM TRX ETC XLM BCH UNI FIL NEAR ALGO VET ICP SAND MANA AXS FTM THETA EOS AAVE GRT SHIB LUNA FTT EGLD XTZ CRV KSM RUNE CHZ ENJ BAT ZEC DASH NEO IOTA HBAR APE GALA ONE"
for s in $SYMS; do for y in 2021 2022 2023 2024 2025 2026; do for m in 01 02 03 04 05 06 07 08 09 10 11 12; do [[ $y-$m > 2026-11 ]] || echo "${s}USDT $y $m"; done; done; done | \
xargs -P 8 -L 1 bash -c 's=$0; y=$1; m=$2; d='"$out"'/dev; [ $y = 2026 ] && d='"$out"'/sealed; f=$d/$s-$y-$m.zip; [ -s "$f" ] || curl -s -m 60 -f -o "$f" "https://data.binance.vision/data/spot/monthly/klines/$s/1h/$s-1h-$y-$m.zip" || rm -f "$f"'
ls "$out/dev" | wc -l; ls "$out/sealed" | wc -l
