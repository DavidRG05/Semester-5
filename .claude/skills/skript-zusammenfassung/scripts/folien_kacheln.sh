#!/usr/bin/env bash
# Rendert ausgewählte Folien klein und legt sie als Kacheln (2 Spalten) zusammen – günstig zum Ansehen.
# Aufruf: folien_kacheln.sh <skript.pdf> <ausgabeordner> <seite> [seite …]
set -euo pipefail
source "$(dirname "$0")/_lokal.sh"
P=$(lokal "$1"); OUT="$2"; shift 2
mkdir -p "$OUT/folien"; rm -f "$OUT/folien"/*.png "$OUT"/kacheln-*.png
for i in "$@"; do pdftoppm -r 55 -png -f "$i" -l "$i" "$P" "$OUT/folien/f"; done
python3 - "$OUT" <<'PY'
import sys, glob, re
from PIL import Image, ImageDraw
out = sys.argv[1]
fs = sorted(glob.glob(out + "/folien/f-*.png"), key=lambda f: int(re.findall(r"(\d+)\.png$", f)[0]))
ims = []
for f in fs:
    im = Image.open(f).convert("RGB"); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 70, 18], fill="black"); d.text((4, 3), "S. " + re.findall(r"(\d+)\.png$", f)[0].lstrip("0"), fill="white")
    ims.append(im)
w, h = ims[0].size
for b in range(0, len(ims), 6):
    ch = ims[b:b+6]
    o = Image.new("RGB", (w*2, h*((len(ch)+1)//2)), "grey")
    for k, i in enumerate(ch): o.paste(i, ((k % 2)*w, (k//2)*h))
    n = f"{out}/kacheln-{b//6+1}.png"; o.save(n); print(n)
PY
