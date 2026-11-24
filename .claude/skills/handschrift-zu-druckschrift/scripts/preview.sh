#!/usr/bin/env bash
# Rendert Seiten eines PDFs zur Sichtprüfung. Sparsam: nur die angegebenen Seiten.
# Aufruf: preview.sh <datei.pdf> <scratch-ordner> [SEITEN] [dpi]
#   SEITEN: "9-10"  |  "ab:Ausfallverhalten" (ab der Seite mit diesem Text bis Ende)  |  leer = Kachelübersicht aller Seiten
# Für Detailprüfung lieber einen Ausschnitt rendern:
#   pdftoppm -r 150 -png -f N -l N -x X -y Y -W B -H H datei.pdf ausschnitt
set -euo pipefail
PDF="$1"; OUT="$2"; SEL="${3:-}"; DPI="${4:-100}"
mkdir -p "$OUT/preview"; rm -f "$OUT/preview"/*.png "$OUT"/uebersicht-*.png
N=$(pdfinfo "$PDF" | awk '/^Pages/{print $2}')
if [ -n "$SEL" ]; then
  if [[ "$SEL" == ab:* ]]; then
    TXT="${SEL#ab:}"; F=""
    for i in $(seq 1 "$N"); do pdftotext -f "$i" -l "$i" "$PDF" - | grep -qF "$TXT" && { F=$i; break; }; done
    [ -z "$F" ] && { echo "Text nicht gefunden: $TXT"; exit 1; }; L=$N
  else F="${SEL%-*}"; L="${SEL#*-}"; fi
  pdftoppm -r "$DPI" -png -f "$F" -l "$L" "$PDF" "$OUT/preview/seite"
  ls "$OUT/preview"/*.png
  exit 0
fi
pdftoppm -r 70 -png "$PDF" "$OUT/preview/s"
python3 - "$OUT" <<'PY'
import sys, glob, re
from PIL import Image
out = sys.argv[1]
fs = sorted(glob.glob(out + "/preview/s-*.png"), key=lambda f: int(re.findall(r"(\d+)\.png$", f)[0]))
ims = [Image.open(f) for f in fs]; w, h = ims[0].size
for b in range(0, len(ims), 6):
    chunk = ims[b:b+6]
    o = Image.new("RGB", (w*3, h*((len(chunk)+2)//3)), "grey")
    for k, i in enumerate(chunk): o.paste(i, ((k % 3)*w, (k//3)*h))
    name = f"{out}/uebersicht-{b//6+1}.png"; o.save(name); print(name, f"(Seiten {b+1}-{b+len(chunk)})")
PY
