#!/usr/bin/env bash
# Setzt eine Zusammenfassung aus Kapiteldateien zusammen und rendert das PDF.
# Aufbau des Quellordners:
#   _kopf.html          <head> mit CSS bis einschließlich <body>; Platzhalter {{KAPITEL}} wird ersetzt
#   kapitel/NN_name.html Inhalt je Kapitel (NN = Kapitelnummer, 00 = Titel, 90–99 = Anhang wie Glossar, nicht in der Fußzeile)
#   _fuss.html          </body></html>
#   img/                Bilder
# Aufruf: build.sh <quellordner> <ziel.pdf>
set -euo pipefail
Q="$(cd "$1" && pwd)"; mkdir -p "$(dirname "$2")"; PDF="$(cd "$(dirname "$2")" && pwd)/$(basename "$2")"
python3 - "$Q" "$(dirname "$0")" <<'PY'
import sys, glob, os, re
q = sys.argv[1]; sys.path.insert(0, sys.argv[2])
from verlinken import verlinke
files = sorted(glob.glob(q + "/kapitel/*.html"))
nums = sorted({int(m.group(1)) for f in files if (m := re.match(r"(\d+)_", os.path.basename(f))) and 0 < int(m.group(1)) < 90})
# Bereiche bilden: 1,2,4,5,6 -> "1–2 und 4–6"
ranges, start = [], None
for i, n in enumerate(nums):
    if start is None: start = n
    if i == len(nums) - 1 or nums[i + 1] != n + 1:
        ranges.append(f"{start}–{n}" if n != start else f"{n}"); start = None
label = ", ".join(ranges[:-1]) + (" und " if len(ranges) > 1 else "") + ranges[-1] if ranges else ""
kopf = open(q + "/_kopf.html", encoding="utf-8").read().replace("{{KAPITEL}}", label)
teile, bericht = verlinke([(os.path.basename(f), open(f, encoding="utf-8").read()) for f in files])
print("\n".join(bericht)) if bericht else None
body = "\n".join(h for _, h in teile)
fuss = open(q + "/_fuss.html", encoding="utf-8").read()
open(q + "/_gesamt.html", "w", encoding="utf-8").write(kopf + body + "\n" + fuss)
print("Kapitel:", label, "| Dateien:", len(files))
PY
bash "$(dirname "$0")/render_pdf.sh" "$Q/_gesamt.html" "$PDF"
