"""Erzeugt aus pdftotext-Ausgabe einen Seiten-Index und eine Kapitelübersicht.
Aufruf: python3 skript_index.py <text.txt> <ziel-ohne-endung>"""
import re
import sys

pages = open(sys.argv[1], encoding="utf-8", errors="replace").read().split("\f")
out, kap, bild = [], {}, []
for i, p in enumerate(pages, 1):
    lines = [l.rstrip() for l in p.splitlines() if l.strip()]
    if not lines and i == len(pages):
        continue
    t = "\n".join(lines)
    out.append(f"=== Seite {i} ===\n{t}\n")
    if len(set(re.findall(r"§\s*(\d+)\s+[A-ZÄÖÜ]", t))) > 2:  # Inhaltsverzeichnis
        continue
    for l in lines[:3]:
        m = re.match(r"\W*§\s*(\d+)\s+(.+)", l)
        if m:
            kap.setdefault(int(m.group(1)), [m.group(2).strip()[:60], []])[1].append(i)
            break
    inhalt = [l for l in lines if not re.match(r"\W*§|\s*Seite\s+\d+|\s*Quelle", l)]
    if len(inhalt) <= 1:
        bild.append(str(i))

open(sys.argv[2] + ".txt", "w", encoding="utf-8").write("\n".join(out))
rows = [f"§ {n:>2} {v[0]:<60} S. {min(v[1])}–{max(v[1])}" for n, v in sorted(kap.items())]
open(sys.argv[2] + "_kapitel.txt", "w", encoding="utf-8").write(
    "\n".join(rows)
    + "\n\nFolien fast ohne Text (Bild/Video, bei Bedarf mit pdftoppm rendern): "
    + ", ".join(bild) + "\n")
print(len(out), "Seiten,", len(kap), "Kapitel")
