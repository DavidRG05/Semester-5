#!/usr/bin/env python3
"""Wandelt die Themenlandkarte (.md) in eine Kapiteldatei für build.sh um.
Aufruf: md2kapitel.py <eingabe.md> <ausgabe.html> [<einschub.html>]
Der optionale Einschub (HTML) enthält Blöcke der Form <!--nach:Überschrift--> … <!--ende-->,
die direkt hinter dem Abschnitt mit dieser Überschrift eingefügt werden, oder <!--ersetze:Überschrift--> … <!--ende-->,
die den Inhalt des Abschnitts (ohne Überschrift) ersetzen."""
import re, sys, html

src, out = sys.argv[1], sys.argv[2]
einschub, ersetze = {}, {}
if len(sys.argv) > 3:
    t = open(sys.argv[3], encoding="utf-8").read()
    for m in re.finditer(r"<!--(nach|ersetze):(.*?)-->(.*?)<!--ende-->", t, re.S):
        (einschub if m.group(1) == "nach" else ersetze)[m.group(2).strip()] = m.group(3)

def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"([✓◐✗])", r'<span class="sym">\1</span>', s)   # Symbole in DejaVu, sonst winzig
    return s

def stand(s):
    c = s.strip()[:1]
    cls = {"✓": "ok", "◐": "teil", "✗": "falsch", "–": "offen"}.get(c, "")
    return f' class="l st {cls}"' if cls else ' class="l"'

lines = open(src, encoding="utf-8").read().splitlines()
o, i, offen = [], 0, None   # offen = Überschrift, deren Einschub noch aussteht

def flush_einschub():
    global offen
    if offen and offen in einschub:
        o.append(einschub[offen])
    offen = None

while i < len(lines):
    l = lines[i]
    if l.startswith("# "):            # Titel steht in 00_titel.html
        i += 1; continue
    if l.startswith("## "):
        flush_einschub()
        t = l[3:].strip(); o.append(f"<h2>{inline(t)}</h2>"); offen = t
        if t in ersetze:
            o.append(ersetze[t]); i += 1
            while i < len(lines) and not lines[i].startswith("## "): i += 1
            continue
    elif l.startswith("### "):
        flush_einschub()
        t = l[4:].strip(); teile = [x.strip() for x in t.split(" · ")]
        o.append(f'<div class="sec"><h3>{inline(teile[0])}</h3>')
        if len(teile) > 1:
            o.append('<p class="hint">' + " · ".join(inline(x) for x in teile[1:]) + "</p>")
        o.append("</div>"); offen = teile[0]
    elif l.startswith("|"):
        rows = []
        while i < len(lines) and lines[i].startswith("|"):
            rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")]); i += 1
        kopf, body = rows[0], rows[2:]
        n = len(kopf)
        if all(not c for c in kopf):    # Tabelle ohne Kopf: Schlüssel/Wert
            o.append('<table class="kv"><tbody>')
            for r in body:
                o.append(f'<tr><td class="k l">{inline(r[0])}</td><td class="l">{inline(r[1])}</td></tr>')
            o.append("</tbody></table>"); continue
        typ = "themen" if kopf[:2] == ["§", "Thema"] else ("formeln" if kopf[0] == "Formel" else "std")
        o.append(f'<table class="{typ}"><thead><tr>' + "".join(f"<th>{inline(c)}</th>" for c in kopf) + "</tr></thead><tbody>")
        for r in body:
            r = (r + [""] * n)[:n]
            zellen = []
            for k, c in enumerate(r):
                h = kopf[k]
                if h == "Dein Stand": a = stand(c)
                elif h in ("Thema", "Formel") or (typ == "std" and k == 0): a = ' class="l"'
                elif h == "§": a = ' class="k"'
                else: a = ""
                zellen.append(f"<td{a}>{inline(c)}</td>")
            o.append("<tr>" + "".join(zellen) + "</tr>")
        o.append("</tbody></table>"); continue
    elif re.match(r"\d+\. ", l):
        o.append('<ol class="top">')
        while i < len(lines) and re.match(r"\d+\. ", lines[i]):
            o.append("<li>" + inline(re.sub(r"^\d+\. ", "", lines[i])) + "</li>"); i += 1
        o.append("</ol>"); continue
    elif l.strip():
        o.append(f"<p>{inline(l.strip())}</p>")
    i += 1
flush_einschub()
open(out, "w", encoding="utf-8").write("\n".join(o) + "\n")
print("geschrieben:", out)
