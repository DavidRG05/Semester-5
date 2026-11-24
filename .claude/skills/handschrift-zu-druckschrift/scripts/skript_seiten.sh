#!/usr/bin/env bash
# Gibt Seiten aus einem Skript-Index aus.  Aufruf: skript_seiten.sh <index.txt> <von> [bis]
set -euo pipefail
F="$1"; A="$2"; B="${3:-$2}"
awk -v a="$A" -v b="$B" '/^=== Seite [0-9]+ ===$/{n=$3+0} n>=a && n<=b' "$F"
