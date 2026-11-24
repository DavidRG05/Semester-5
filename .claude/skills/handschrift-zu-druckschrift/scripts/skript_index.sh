#!/usr/bin/env bash
# Legt einmalig einen Text-Index eines Vorlesungsskripts an (spart späteres Rendern/Suchen).
# Aufruf: skript_index.sh <skript.pdf> <zielordner> <kurzname>
# Ergebnis: <ziel>/<kurzname>.txt          Volltext mit Markern "=== Seite N ==="
#           <ziel>/<kurzname>_kapitel.txt  Seitenbereich je Kapitel (§ N …) + Folien fast ohne Text
set -euo pipefail
SRC="$1"; Z="$2"; NAME="$3"; mkdir -p "$Z"
TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT
timeout 300 cp "$SRC" "$TMP/s.pdf"          # lokal kopieren (Google Drive ist langsam)
pdftotext -layout "$TMP/s.pdf" "$TMP/s.txt"
python3 "$(dirname "$0")/skript_index.py" "$TMP/s.txt" "$Z/$NAME"
