#!/usr/bin/env bash
# Rendert eine HTML-Datei mit WeasyPrint zu PDF. Legt die venv bei Bedarf an.
# Aufruf: render_pdf.sh <datei.html> <ziel.pdf>
set -euo pipefail
HTML="$1"; PDF="$2"
VENV="${HANDSCHRIFT_VENV:-$HOME/.cache/handschrift-skill/venv}"
if [ ! -x "$VENV/bin/weasyprint" ]; then
  echo "WeasyPrint wird installiert nach $VENV ..."
  mkdir -p "$(dirname "$VENV")"
  if command -v uv >/dev/null; then
    uv venv -q "$VENV" && uv pip install -q --python "$VENV/bin/python" weasyprint
  else
    python3 -m venv "$VENV" && "$VENV/bin/pip" install -q weasyprint
  fi
fi
# im HTML-Ordner ausführen, damit relative Bildpfade (img/...) stimmen
cd "$(dirname "$HTML")"
"$VENV/bin/weasyprint" "$(basename "$HTML")" "$PDF"
pdfinfo "$PDF" | grep -E "Pages|File size"
