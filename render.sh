#!/bin/sh
# Rebuild and render all article graphics (needs shot-scraper). Format name:height
cd "$(dirname "$0")"
python3 sim/editorial.py >/dev/null
python3 sim/mena_figure.py >/dev/null
for f in cover:630 01_visit_disappears:570 02_public_numbers:620 03_mena_first_movers_v2:690 04_scenarios:560 05_keep_vs_lose:560 06_landscape:660 07_seven_locks:580; do
  n=${f%%:*}; h=${f##*:}
  shot-scraper "$PWD/charts/$n.html" -o "$PWD/charts/$n.png" --width 1200 --height $h --retina >/dev/null
done
ls charts/*.png
