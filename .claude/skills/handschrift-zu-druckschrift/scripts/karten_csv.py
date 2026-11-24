"""Exportiert karten.txt als CSV für Karteikarten-Programme.

Aufruf: python3 karten_csv.py <karten.txt> <ziel_ohne_endung>
Erzeugt:
  <ziel>.csv       reiner Text (Quizlet, Brainyoo, GoodNotes, Excel …): Spalten Frage, Antwort, Kapitel;
                   Komma-getrennt, UTF-8 mit BOM, Zeilenumbrüche innerhalb der Felder
  <ziel>_Anki.csv  mit HTML-Formatierung (Tabellen, fett, tiefgestellt) und Anki-Kopfzeilen;
                   Kapitel als Schlagwort (Tag)
"""
import csv, html, re, sys

src, ziel = sys.argv[1], sys.argv[2]
karten, kap, cur = [], ("", ""), None
for z in open(src, encoding="utf-8").read().splitlines():
    if z.startswith("%"):
        continue
    if z.startswith("# "):
        m = re.match(r"#\s+(\S+)\s+(.*)", z); kap = (m.group(1), m.group(2).strip()); cur = None
    elif z.startswith("F:"):
        cur = {"kap": kap, "f": z[2:].strip(), "a": ""}; karten.append(cur)
    elif z.startswith("A:") and cur:
        cur["a"] = z[2:].strip()
    elif cur:
        cur["a"] += "\n" + z


def text(h):
    """HTML der Karten → lesbarer Klartext."""
    h = re.sub(r"<sub>(.*?)</sub>", lambda m: "_" + m.group(1), h)
    h = re.sub(r"<sup>(.*?)</sup>", lambda m: "^" + (m.group(1) if len(m.group(1)) == 1 else f"({m.group(1)})"), h)
    h = re.sub(r"<t[hd][^>]*>\s*</t[hd]>", "", h)                   # leere Eckzelle
    h = re.sub(r"<tr[^>]*>", "\n", h)
    h = re.sub(r"</t[hd]>\s*<t[hd][^>]*>", " | ", h)
    h = re.sub(r"<li[^>]*>", "\n• ", h)
    h = re.sub(r'<span class="f">(.*?)</span>', lambda m: "\n" + m.group(1) + "\n", h, flags=re.S)
    h = re.sub(r"<(p|ol|ul|table)[^>]*>", "\n", h)
    h = re.sub(r"</(p|ol|ul|table)>", "\n", h)
    h = re.sub(r"<br\s*/?>", "\n", h)
    h = re.sub(r"<[^>]+>", "", h)
    h = html.unescape(h).replace("\xa0", " ")
    zeilen = [re.sub(r"[ \t]+", " ", l).strip(" |") for l in h.splitlines()]
    return "\n".join(l for l in zeilen if l)


def absatz_html(a):
    out = []
    for b in re.split(r"\n\s*\n", a.strip()):
        b = b.strip()
        if b:
            out.append(b if re.match(r"<(p|ul|ol|table|div)[\s>]", b) else f"<div>{b}</div>")
    h = "".join(out).replace("\n", " ")
    # Anki kennt unser CSS nicht → Formatierung inline
    stil = {'class="f"': 'style="display:block;text-align:center;background:#f4f7fc;border-left:3px solid #1f4e8c;padding:4px;margin:4px 0"',
            'class="r"': 'style="color:#b3261e;font-weight:bold"',
            'class="k"': 'style="background:#eaf1fb;font-weight:bold;color:#1f4e8c"'}
    for a, b in stil.items():
        h = h.replace(a, b)
    h = h.replace("<table>", '<table style="border-collapse:collapse;margin:4px auto" border="1" cellpadding="4">')
    h = h.replace("<th>", '<th style="background:#1f4e8c;color:#fff">')
    return h


def tag(k):
    nr, t = k
    t = t.translate(str.maketrans({"ä": "ae", "ö": "oe", "ü": "ue", "ß": "ss", " ": "_"}))
    return f"Kap{int(nr):02d}_" + re.sub(r"[^A-Za-z0-9_]", "", t) if nr.isdigit() else re.sub(r"\W", "", t)


with open(ziel + ".csv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f, quoting=csv.QUOTE_ALL)
    w.writerow(["Frage", "Antwort", "Kapitel"])
    for k in karten:
        w.writerow([text(k["f"]), text(k["a"]), f"{k['kap'][0]} {k['kap'][1]}".strip()])

with open(ziel + "_Anki.csv", "w", encoding="utf-8", newline="") as f:
    f.write("#separator:comma\n#html:true\n#columns:Frage,Antwort,Tags\n#tags column:3\n")
    w = csv.writer(f, quoting=csv.QUOTE_ALL)
    for k in karten:
        w.writerow([k["f"], absatz_html(k["a"]), tag(k["kap"])])

print(f"{len(karten)} Karten → {ziel}.csv und {ziel}_Anki.csv")
