#!/usr/bin/env bash
# Analysiert eine gemischte (getippt/handschriftlich) PDF-Zusammenfassung – sparsam:
# rendert NUR handschriftliche/gemischte Seiten (eine Auflösung) und extrahiert Bilder.
# Aufruf: analyse_pdf.sh <datei.pdf> <scratch-ordner> [--alle] [--farben]
#   --alle    auch getippte Seiten rendern (nur für eine neue Stilvorlage nötig)
#   --farben  häufigste Farben der ersten getippten Seite ausgeben (nur für eine neue Stilvorlage nötig)
set -euo pipefail
PDF="$1"; OUT="${2:-./analyse}"; ALLE=0; FARBEN=0
for a in "${@:3}"; do case "$a" in --alle) ALLE=1;; --farben) FARBEN=1;; esac; done
mkdir -p "$OUT/pages" "$OUT/img"; rm -f "$OUT/pages"/*.png
cp "$PDF" "$OUT/original.pdf"; P="$OUT/original.pdf"   # lokal kopieren (Google Drive ist langsam)
N=$(pdfinfo "$P" | awk '/^Pages/{print $2}')
echo "Seiten: $N"
HAND=(); TIPP=()
for i in $(seq 1 "$N"); do
  F=$(pdffonts -f "$i" -l "$i" "$P" | awk 'NR>2{print $1}' | sed 's/^[A-Z]*+//')
  if [ -z "$F" ]; then T="nur Tinte/Bild"; HAND+=("$i")
  elif ! echo "$F" | grep -qE '^\.(SFUI|AppleSDGothic|PingFang)'; then T="getippt"; TIPP+=("$i")
  elif echo "$F" | grep -qvE '^\.(SFUI|AppleSDGothic|PingFang)'; then T="gemischt (Randnotizen prüfen)"; HAND+=("$i")
  else T="Handschrift"; HAND+=("$i"); fi
  echo "  Seite $i: $T"
done
RENDER=("${HAND[@]}"); [ "$ALLE" = 1 ] && RENDER=($(seq 1 "$N"))
for i in "${RENDER[@]}"; do pdftoppm -r 130 -png -f "$i" -l "$i" "$P" "$OUT/pages/s"; done
echo "Gerendert (130 dpi):"; ls "$OUT/pages" 2>/dev/null | sed 's/^/  /'

pdfimages -png "$P" "$OUT/img/i" 2>/dev/null || true
( cd "$OUT/img" && shopt -s nullglob && f=(*.png) && [ ${#f[@]} -gt 0 ] && md5sum "${f[@]}" | sort | awk 'seen[$1]++{print $2}' | xargs -r rm -f ) || true
echo "Eingebettete Bilder (ohne Duplikate):"; ls -la "$OUT/img" | awk 'NR>3{print "  "$9" "$5" B"}'

if [ "$FARBEN" = 1 ] && [ ${#TIPP[@]} -gt 0 ]; then
  pdftoppm -r 100 -png -f "${TIPP[0]}" -l "${TIPP[0]}" "$P" "$OUT/farbe"
  python3 - "$OUT"/farbe-*.png <<'PY'
import sys
from collections import Counter
from PIL import Image
im = Image.open(sys.argv[1]).convert("RGB")
data = im.get_flattened_data() if hasattr(im, "get_flattened_data") else im.getdata()
print("Häufigste Farben:", ", ".join("#%02x%02x%02x" % c for c, n in Counter(data).most_common(8)))
PY
fi
pdftotext -layout "$P" "$OUT/text.txt"
echo "iOS-Texterkennung (nur Anhaltspunkt): $OUT/text.txt"
