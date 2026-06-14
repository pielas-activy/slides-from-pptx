#!/bin/bash
# score.sh <slajd.html> <wzorzec.png> <render-out.png> [--structure]
# Renderuje slajd HTML i liczy SSIM wzgledem wzorca (PNG od usera albo render).
# Wypisuje: SSIM=0.xxx  (im wyzej tym wierniej). Render zapisuje do <render-out.png> do obejrzenia.
HERE="$(cd "$(dirname "$0")" && pwd)"
node "$HERE/shot.mjs" "$1" "$3" 2>/dev/null
echo -n "SSIM="; python3 "$HERE/ssim.py" "$3" "$2" ${4:-}
