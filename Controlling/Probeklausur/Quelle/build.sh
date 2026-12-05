#!/usr/bin/env bash
# Baut Probeklausur und Lösung als PDF (WeasyPrint aus der venv des Skills handschrift-zu-druckschrift).
# Aufruf: bash build.sh            (aus beliebigem Ordner)
set -euo pipefail
Q="$(cd "$(dirname "$0")" && pwd)"; ZIEL="$(dirname "$Q")"
VENV="${HANDSCHRIFT_VENV:-$HOME/.cache/handschrift-skill/venv}"
if [ ! -x "$VENV/bin/weasyprint" ]; then python3 -m venv "$VENV" && "$VENV/bin/pip" install -q weasyprint; fi
cd "$Q"
for paar in "klausur.html:Probeklausur_Controlling.pdf" "loesung.html:Probeklausur_Controlling_Loesung.pdf"; do
  src="${paar%%:*}"; pdf="${paar##*:}"
  [ -f "$src" ] || continue
  "$VENV/bin/weasyprint" "$src" "$ZIEL/$pdf" 2>&1 | grep -v "HarfBuzz-Subset" || true
  echo "$pdf: $(pdfinfo "$ZIEL/$pdf" | grep Pages | tr -s ' ')"
done
