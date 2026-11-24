#!/usr/bin/env bash
# Zeigt, welche Skript-Kapitel in einer Zusammenfassung schon vorhanden sind und welche fehlen.
# Aufruf: status.sh <quellordner>   (erwartet kapitel/NN_*.html und skripte/teil*_kapitel.txt)
set -euo pipefail
Q="$1"
VORH=$(ls "$Q/kapitel" 2>/dev/null | sed -n 's/^\([0-9][0-9]\)_.*/\1/p' | sed 's/^0//' | grep -v '^0$' | sort -n | tr '\n' ' ')
echo "Vorhanden: ${VORH:-keine}"
echo "Kapitel laut Skript-Index:"
for f in "$Q"/skripte/teil*_kapitel.txt; do
  [ -f "$f" ] || continue
  grep '^§' "$f" | while read -r _ n rest; do
    if echo " $VORH " | grep -q " $n "; then s="✓"; else s="fehlt"; fi
    printf "  %-6s § %-3s %s  (%s)\n" "$s" "$n" "$rest" "$(basename "$f" _kapitel.txt)"
  done
done
