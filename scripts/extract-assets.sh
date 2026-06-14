#!/bin/bash
# extract-assets.sh <prezentacja.pptx> [folder-wyjsciowy]
# Wyciaga WSZYSTKIE grafiki z .pptx (plik .pptx to zwykly ZIP) do jednego folderu.
# Zero klikania "zapisz jako grafike" w PowerPoincie. Konwertuje tez SVG -> PNG, jesli jest ImageMagick.
set -e
PPTX="$1"; OUT="${2:-./assets}"
[ -f "$PPTX" ] || { echo "Brak pliku: $PPTX"; exit 1; }
mkdir -p "$OUT"
unzip -o -j "$PPTX" 'ppt/media/*' -d "$OUT" >/dev/null 2>&1 || true
echo "Wyciagniete assety: $(ls "$OUT" 2>/dev/null | wc -l | tr -d ' ') plikow -> $OUT"
echo "Typy:"; ls "$OUT" 2>/dev/null | sed 's/.*\.//' | sort | uniq -c
# SVG (ksztalty wektorowe) dzialaja w HTML wprost (<img src="...svg">), wiec NIE konwertujemy ich
# automatycznie (magick na SVG potrafi wisiec). Jesli koniecznie chcesz PNG z konkretnego SVG:
#   magick -background none -density 200 plik.svg plik.png
SVG=$(ls "$OUT"/*.svg 2>/dev/null | wc -l | tr -d ' ')
[ "$SVG" -gt 0 ] && echo "(jest $SVG plikow SVG - uzywaj ich w HTML wprost, nie trzeba konwertowac)"
