#!/usr/bin/env bash
# Baut Karteikarten-PDF aus karten.txt und prüft, dass jede Antwort auf eine Seite passt.
# Aufruf: karteikarten.sh <karten.txt> <ziel.pdf> "<Titel>"
set -euo pipefail
D="$(cd "$(dirname "$0")" && pwd)"
K="$(cd "$(dirname "$1")" && pwd)/$(basename "$1")"
mkdir -p "$(dirname "$2")"; PDF="$(cd "$(dirname "$2")" && pwd)/$(basename "$2")"
HTML="$(dirname "$K")/_karten.html"
python3 "$D/karteikarten.py" "$K" "$HTML" "${3:-Karteikarten}"
bash "$D/render_pdf.sh" "$HTML" "$PDF" 2>&1 | grep -v -i warning || true
N=$(grep -c '^F:' "$K"); P=$(pdfinfo "$PDF" | awk '/^Pages/ {print $2}')
if [ "$P" -ne $((2 * N)) ]; then
  echo "ACHTUNG: $P Seiten statt $((2 * N)) – mindestens eine Antwort ist zu lang. Erste Abweichung:"
  pdftotext -layout "$PDF" - | python3 -c "
import sys, re
seiten = sys.stdin.read().split('\f')
for i, s in enumerate(seiten[:-1], 1):
    erw = 'Antwort' if i % 2 == 0 else 'umblättern'
    if erw not in s:
        print('  Seite', i, ':', ' '.join(s.split())[:120]); break
"
else
  echo "OK: $N Karten, $P Seiten"
fi
