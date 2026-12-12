#!/bin/sh
# Render chart HTML to PNG (needs shot-scraper). Format name:height
cd "$(dirname "$0")"
for f in cover:630 01_visit_disappears:600 02_public_numbers:640 03_mena_first_movers_v2:690 04_scenarios:680 05_keep_vs_lose:620 06_landscape:660 07_seven_locks:560; do
  n=${f%%:*}; h=${f##*:}
  shot-scraper "$PWD/charts/$n.html" -o "$PWD/charts/$n.png" --width 1200 --height $h --retina >/dev/null
done
ls charts/*.png
