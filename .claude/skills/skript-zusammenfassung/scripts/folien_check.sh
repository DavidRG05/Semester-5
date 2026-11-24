#!/usr/bin/env bash
# Kurzübersicht über einen Folienbereich: Textmenge, Notizen des Nutzers (iOS-Handschrift), Bild-Folien.
# Aufruf: folien_check.sh <skript.pdf> <von> <bis>
set -euo pipefail
source "$(dirname "$0")/_lokal.sh"
P=$(lokal "$1"); A="$2"; B="$3"
printf "%-6s %-6s %-9s %s\n" Seite Zeilen Notiz Titel
for i in $(seq "$A" "$B"); do
  T=$(pdftotext -layout -f "$i" -l "$i" "$P" - 2>/dev/null | grep -v '^\s*$' || true)
  Z=$(echo "$T" | grep -cvE '^\s*(§|Seite\s+[0-9]+|Quelle)' || true)
  NOTIZ=$(pdffonts -f "$i" -l "$i" "$P" | awk 'NR>2{print $1}' | grep -qE '\+\.(SFUI|AppleSDGothic|PingFang)' && echo "JA" || echo "-")
  TITEL=$(echo "$T" | grep -vE '^\s*(§|Seite)' | head -1 | sed 's/^\s*//' | cut -c1-60 || true)
  KZ=""; [ "$Z" -le 1 ] && KZ=" [Bild-Folie]"
  printf "%-6s %-6s %-9s %s%s\n" "$i" "$Z" "$NOTIZ" "$TITEL" "$KZ"
done
echo
echo "Notiz = JA: Folie hat handschriftliche Anmerkungen des Nutzers → mit folien_kacheln.sh ansehen (z. B. 'kommt nicht in der Klausur dran')."
