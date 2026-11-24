#!/usr/bin/env python3
"""Prüft karten.txt vor dem Bauen: zählt Karten je Kapitel und meldet Antworten, die wahrscheinlich
nicht auf eine A6-Kartenseite passen (zu viel Text, zu viele Tabellenzeilen/Listenpunkte) oder Fragen,
die für die Vorderseite zu lang sind.
Aufruf: python3 karten_check.py <karten.txt>
"""
import re, sys
from collections import OrderedDict

text = open(sys.argv[1], encoding="utf-8").read().splitlines()
kap, karten, cur = None, [], None
for z in text:
    if z.startswith("%"):
        continue
    if z.startswith("# "):
        kap = z[2:].strip(); cur = None
    elif z.startswith("F:"):
        cur = {"kap": kap, "f": z[2:].strip(), "a": ""}; karten.append(cur)
    elif cur is not None:
        cur["a"] += ("\n" if cur["a"] else "") + (z[2:].strip() if z.startswith("A:") else z)

je = OrderedDict()
warn = 0
for i, k in enumerate(karten, 1):
    je[k["kap"]] = je.get(k["kap"], 0) + 1
    a = k["a"]
    plain = re.sub(r"<[^>]+>", "", a)
    zeilen = len(re.findall(r"<tr", a)) + len(re.findall(r"<li", a)) + len(re.findall(r'class="f"', a)) \
        + len(re.findall(r"\n\s*\n", a.strip()))
    # grobe Schätzung: ca. 70 Zeichen je Zeile, max. ca. 11 Zeilen auf der Rückseite
    last = len(plain) / 70 + zeilen * 0.6
    if not a.strip():
        print(f"FEHLT  Karte {i}: keine Antwort – {k['f'][:60]}"); warn += 1
    elif last > 11:
        print(f"LANG   Karte {i} (~{last:.0f} Zeilen): {k['f'][:70]}"); warn += 1
    if len(re.sub(r"<[^>]+>", "", k["f"])) > 230:
        print(f"FRAGE  Karte {i}: Vorderseite sehr lang ({len(k['f'])} Zeichen)"); warn += 1
print("\n".join(f"  {n:3d}  {kp}" for kp, n in je.items()))
print(f"{len(karten)} Karten, {warn} Hinweise")
