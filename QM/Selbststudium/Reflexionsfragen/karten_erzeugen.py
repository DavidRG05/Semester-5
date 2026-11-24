#!/usr/bin/env python3
"""Schreibt karteikarten/karten.txt aus den Daten in reflexionsfragen.py (eine gemeinsame Quelle).
Danach: karteikarten.sh karteikarten/karten.txt <ziel.pdf> "<Titel>" und karten_csv.py (Skill handschrift-zu-druckschrift)."""
import re
from pathlib import Path
from reflexionsfragen import KAPITEL

HIER = Path(__file__).resolve().parent
z = ["% Erzeugt von karten_erzeugen.py – nicht von Hand bearbeiten, sondern reflexionsfragen.py ändern."]
for kap, titel, folie, quelle, fragen in KAPITEL:
    z.append(f"\n# {kap} {titel}")
    for i, (f, a) in enumerate(fragen, 1):
        f = re.sub(r"<(?!br>)[^>]+>", "", f)   # <br> für Zeilenumbrüche auf der Vorderseite behalten
        a = a.replace("<br>", "\n\n")
        z.append(f"F: {kap}.{i} {f}")
        z.append(f"A: {a}\n")
(HIER / "karteikarten").mkdir(exist_ok=True)
(HIER / "karteikarten" / "karten.txt").write_text("\n".join(z) + "\n", encoding="utf-8")
print("karten.txt:", sum(len(k[4]) for k in KAPITEL), "Karten")
