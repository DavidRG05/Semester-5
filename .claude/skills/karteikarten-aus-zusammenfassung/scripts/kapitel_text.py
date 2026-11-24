#!/usr/bin/env python3
"""Liest Kapiteldateien einer Zusammenfassung (Quelle_<Thema>/kapitel/NN_*.html) token-sparend aus.

Aufruf:
  python3 kapitel_text.py <quellordner> [--kap 1,2,5] [--nur-def]
Ausgabe (stdout), je Kapitel:
  ## <Kapitelüberschrift>
  ### / #### Abschnitte
  [DEF id] Definitionskasten (.box mit id="g-…" oder „Definition …:“)
  [MERKE] roter Merksatz (.box.red)
  [TAB] Tabellen zeilenweise „Zelle | Zelle“
  [NICHT KLAUSURRELEVANT] Abschnitte mit diesem Tag (für Karten überspringen)
SVG-Grafiken, Quellenzeilen (.src) und Reflexionsfragen-Kästen werden weggelassen.
Mit --nur-def nur die Definitionen ausgeben (Vorschläge für Definitionskarten).
"""
import re, sys, html
from pathlib import Path

args = sys.argv[1:]
if not args:
    sys.exit(__doc__)
quelle = Path(args[0])
nur_def = "--nur-def" in args
kaps = None
if "--kap" in args:
    kaps = {int(x) for x in args[args.index("--kap") + 1].split(",")}


def klar(s):
    s = re.sub(r"<br\s*/?>", " / ", s)
    s = re.sub(r"<[^>]+>", "", s)
    s = html.unescape(s).replace("\xad", "")
    return re.sub(r"\s+", " ", s).strip()


for datei in sorted((quelle / "kapitel").glob("[0-9][0-9]_*.html")):
    nr = int(datei.name[:2])
    if nr == 0 or nr >= 90 or (kaps and nr not in kaps):
        continue
    s = datei.read_text(encoding="utf-8")
    s = re.sub(r"<svg.*?</svg>", "", s, flags=re.S)
    s = re.sub(r'<p class="src">.*?</p>', "", s, flags=re.S)
    s = re.sub(r'<div class="box"><b>(Reflexionsfragen|Zwischenfragen).*?</ol>.*?</div>', "", s, flags=re.S)
    aus = []
    # Blöcke der Reihe nach finden
    muster = re.compile(
        r'(?P<h><h(?P<lv>[234])[^>]*>(?P<ht>.*?)</h(?P=lv)>)'
        r'|(?P<box><(?P<tag>div|p) class="box(?P<red> red)?"(?P<attr>[^>]*)>(?P<bt>.*?)</(?P=tag)>)'
        r'|(?P<tab><table.*?</table>)'
        r'|(?P<p><(?:p|li)(?: [^>]*)?>(?P<pt>.*?)</(?:p|li)>)'
        r'|(?P<card><div class="card".*?<div class="hd"[^>]*>(?P<ct>.*?)</div><div class="bd">(?P<cb>.*?)</div></div>)'
        r'|(?P<step><div class="step"[^>]*>(?P<st>.*?)</div>)',
        re.S)
    for m in muster.finditer(s):
        if m.group("h"):
            lv = int(m.group("lv")); t = klar(m.group("ht"))
            if "nicht klausurrelevant" in t:
                t = t.replace("nicht klausurrelevant", "").strip() + "  [NICHT KLAUSURRELEVANT]"
            aus.append(("#" * lv) + " " + t)
        elif m.group("box"):
            t = klar(m.group("bt")); idm = re.search(r'id="(g-[^"]+)"', m.group("attr") or "")
            if m.group("red"):
                if not nur_def: aus.append("[MERKE] " + t)
            elif idm or t.startswith("Definition"):
                aus.append(f"[DEF {idm.group(1) if idm else '-'}] " + t)
            elif not nur_def:
                aus.append("[BOX] " + t)
        elif nur_def:
            continue
        elif m.group("tab"):
            zeilen = re.findall(r"<tr[^>]*>(.*?)</tr>", m.group("tab"), flags=re.S)
            aus.append("[TAB]")
            for z in zeilen:
                zellen = [klar(c) for c in re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", z, flags=re.S)]
                aus.append("  " + " | ".join(c for c in zellen if c))
        elif m.group("card"):
            aus.append(f"[KARTE] {klar(m.group('ct'))}: {klar(m.group('cb'))}")
        elif m.group("step"):
            aus.append("[SCHRITT] " + klar(m.group("st")))
        elif m.group("p"):
            t = klar(m.group("pt"))
            if t: aus.append(t)
    if nur_def:
        aus = [a for a in aus if a.startswith("[DEF") or a.startswith("## ")]
    print("\n".join(aus) + "\n")
