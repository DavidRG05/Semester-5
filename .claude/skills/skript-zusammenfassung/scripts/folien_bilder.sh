#!/usr/bin/env bash
# Extrahiert eingebettete Bilder aus einem Folienbereich (Dateiname enthält die Seite), ohne Duplikate und Kleinkram.
# Aufruf: folien_bilder.sh <skript.pdf> <ausgabeordner> <von> <bis>
set -euo pipefail
source "$(dirname "$0")/_lokal.sh"
P=$(lokal "$1"); OUT="$2"; A="$3"; B="$4"
mkdir -p "$OUT"; rm -f "$OUT"/b-*.png
pdfimages -png -p -f "$A" -l "$B" "$P" "$OUT/b"
python3 - "$OUT" <<'PY'
import sys, glob, os, hashlib
from PIL import Image
seen = set()
for f in sorted(glob.glob(sys.argv[1] + "/b-*.png")):
    im = Image.open(f); h = hashlib.md5(open(f, "rb").read()).hexdigest()
    # Logos/Icons/Masken (klein oder einfarbig) und Duplikate entfernen
    if h in seen or im.width < 150 or im.height < 100 or os.path.getsize(f) < 10000:
        os.remove(f); continue
    seen.add(h); print(os.path.basename(f), f"{im.width}x{im.height}", f"{os.path.getsize(f)//1024} KB")
PY
echo "Format: b-<Seite>-<Nr>.png. Nur Fotos/Produktbilder übernehmen, Diagramme neu zeichnen."
