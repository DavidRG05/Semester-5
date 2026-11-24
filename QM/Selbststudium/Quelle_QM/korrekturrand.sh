#!/usr/bin/env bash
# Baut die Zusammenfassung und erzeugt daraus eine Korrekturversion:
# gleiche A4-Seite (identischer Umbruch), rechts ein zusätzlicher weißer Rand für handschriftliche Korrekturen.
# Aufruf: korrekturrand.sh <ziel_korrektur.pdf> [randbreite_mm=80]
# Finale Version ohne Rand: bash $H/scripts/build.sh <quellordner> <ziel.pdf>
set -euo pipefail
Q="$(cd "$(dirname "$0")" && pwd)"; Z="$1"; R="${2:-80}"
H="${H_SKILL:-$HOME/.claude/skills/handschrift-zu-druckschrift/scripts}"
mkdir -p "$(dirname "$Z")"; ZA="$(cd "$(dirname "$Z")" && pwd)/$(basename "$Z")"
bash "$H/build.sh" "$Q" "$Q/.a4_tmp.pdf" >/dev/null; rm -f "$Q/.a4_tmp.pdf"
W=$((210 + R)); MR=$((17 + R))
python3 - "$Q/_gesamt.html" "$Q/_gesamt_rand.html" "$W" "$MR" <<'PY'
import sys
s = open(sys.argv[1], encoding="utf-8").read()
w, mr = sys.argv[3], sys.argv[4]
css = f"""<style>
@page {{ size: {w}mm 297mm; margin-right: {mr}mm; }}
.korr-rand {{ position: fixed; left: 193mm; top: -16mm; width: {int(w)-210}mm; height: 297mm;
  border-left: 0.35mm solid #9a9a9a; background: #fcfcfc; }}
.korr-rand span {{ display: block; margin: 6mm 0 0 4mm; font-size: 8pt; color: #9a9a9a; }}
</style>
</head>"""
s = s.replace("</head>", css, 1).replace("<body>", '<body><div class="korr-rand"><span>Korrekturen</span></div>', 1)
open(sys.argv[2], "w", encoding="utf-8").write(s)
PY
bash "$H/render_pdf.sh" "$Q/_gesamt_rand.html" "$ZA"
