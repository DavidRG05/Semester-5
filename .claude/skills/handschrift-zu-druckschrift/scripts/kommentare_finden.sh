#!/usr/bin/env bash
# Findet handschriftliche Kommentare, die der Nutzer in ein von uns erzeugtes PDF geschrieben hat:
# vergleicht jede Seite pixelweise mit dem Original und schneidet nur die geänderten Bereiche aus.
# Aufruf: kommentare_finden.sh <kommentiert.pdf> <original.pdf> <ausgabeordner>
# Ergebnis: <out>/kommentar-SS.png (Ausschnitt je kommentierter Seite, 130 dpi, mit Seitenmarke)
set -euo pipefail
K="$1"; O="$2"; OUT="$3"
mkdir -p "$OUT/k" "$OUT/o" "$OUT/hi"; rm -f "$OUT"/k/*.png "$OUT"/o/*.png "$OUT"/hi/*.png "$OUT"/kommentar-*.png
pdftoppm -r 40 -png "$K" "$OUT/k/p" 2>/dev/null
pdftoppm -r 40 -png "$O" "$OUT/o/p" 2>/dev/null
python3 - "$OUT" "$K" <<'PY'
import sys, glob, os, subprocess
from PIL import Image, ImageChops, ImageDraw
out, pdf = sys.argv[1], sys.argv[2]
k = 130 / 40
for f in sorted(glob.glob(out + "/k/p-*.png")):
    name = os.path.basename(f); o = out + "/o/" + name
    if not os.path.exists(o):
        print(name, "fehlt im Original"); continue
    a = Image.open(f).convert("L"); b = Image.open(o).convert("L").resize(a.size)
    d = ImageChops.difference(a, b).point(lambda x: 255 if x > 60 else 0)
    bb = d.getbbox()
    if not bb or d.histogram()[255] < 20:   # weniger als 20 geänderte Pixel = Rauschen
        continue
    seite = int(name[2:-4])
    subprocess.run(["pdftoppm", "-r", "130", "-png", "-f", str(seite), "-l", str(seite), pdf, out + "/hi/s"], check=True)
    hi = sorted(glob.glob(out + "/hi/s-*.png"))[-1]
    im = Image.open(hi); w, h = im.size; m = 40
    c = im.crop((max(0, int(bb[0]*k) - m), max(0, int(bb[1]*k) - m), min(w, int(bb[2]*k) + m), min(h, int(bb[3]*k) + m)))
    dr = ImageDraw.Draw(c); dr.rectangle([0, 0, 60, 16], fill="black"); dr.text((3, 2), f"S. {seite}", fill="white")
    ziel = f"{out}/kommentar-{seite:02d}.png"; c.save(ziel); os.remove(hi)
    print(ziel, c.size)
PY
