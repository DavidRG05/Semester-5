"""Karteikarten-PDF für GoodNotes / PDF-Reader im Design der Zusammenfassungen.

Aufruf:  python3 karteikarten.py <karten.txt> <ausgabe.html> "<Titel>"
         danach render_pdf.sh <ausgabe.html> <ziel.pdf>   (oder: karteikarten.sh)

Format von karten.txt:
    # 1 Einführung                 ← Kapitel (Nummer + Titel), wird Lesezeichen
    F: Was ist …?                   ← Frage (eine Zeile)
    A: Antwort, HTML erlaubt        ← Antwort, darf über mehrere Zeilen gehen (bis zur nächsten F:/#-Zeile)
    % Kommentar                     ← wird ignoriert

Jede Karte = 2 Seiten im Format A6 quer: Vorderseite (Frage), Rückseite (Antwort). In GoodNotes blättert man
zum Umdrehen eine Seite weiter. PDF-Gliederung: Kapitel > Fragen.
Passt eine Antwort nicht auf eine Seite, verschiebt sich die Paarung. Das Skript karteikarten.sh prüft das.
"""
import sys, re, html

src, out, titel = sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else "Karteikarten"
karten, kap = [], ("", "")
cur = None
for zeile in open(src, encoding="utf-8").read().splitlines():
    if zeile.startswith("%"):
        continue
    if zeile.startswith("# "):
        m = re.match(r"#\s+(\S+)\s+(.*)", zeile)
        kap = (m.group(1), m.group(2).strip()); cur = None
    elif zeile.startswith("F:"):
        cur = {"kap": kap, "f": zeile[2:].strip(), "a": ""}; karten.append(cur)
    elif zeile.startswith("A:") and cur is not None:
        cur["a"] = zeile[2:].strip()
    elif cur is not None:
        cur["a"] += "\n" + zeile          # Leerzeilen bleiben erhalten = Absatzgrenze

CSS = """
@page { size: 148mm 105mm; margin: 0; }
* { box-sizing: border-box; }
body { margin: 0; font-family: "Times New Roman", "Liberation Serif", "DejaVu Serif", serif; color: #1a1a1a; }
.seite { width: 148mm; height: 105mm; page-break-after: always; position: relative; overflow: hidden; }
.kopf { height: 9mm; padding: 0 6mm; display: flex; align-items: center; justify-content: space-between;
        font-family: "DejaVu Sans", sans-serif; font-size: 7.5pt; }
.vorn .kopf { background: #1f4e8c; color: #fff; }
.hinten .kopf { background: #eaf1fb; color: #1f4e8c; border-bottom: 0.6pt solid #1f4e8c; }
.frage { position: absolute; top: 9mm; bottom: 9mm; left: 10mm; right: 10mm; display: flex; align-items: center;
         justify-content: center; text-align: center; font-size: 16pt; font-weight: bold; color: #1f4e8c; line-height: 1.3; }
.fuss { position: absolute; bottom: 3mm; left: 6mm; right: 6mm; font-family: "DejaVu Sans", sans-serif; font-size: 6.5pt;
        color: #888; display: flex; justify-content: space-between; }
.fklein { padding: 2.5mm 7mm 0 7mm; font-size: 9pt; color: #777; font-style: italic; }
.antwort { padding: 1.5mm 7mm 0 7mm; font-size: 12pt; line-height: 1.32; }
.antwort p { margin: 0 0 1.6mm 0; }
.antwort ul { margin: 0 0 1.6mm 0; padding-left: 4.5mm; }
.antwort li { margin: 0 0 0.6mm 0; }
.antwort b { color: #1f4e8c; }
.antwort .r { color: #b3261e; font-weight: bold; }
.antwort .f { display: block; text-align: center; font-size: 12.5pt; margin: 1mm 0 1.6mm 0; padding: 1.2mm;
              background: #f4f7fc; border-left: 2pt solid #1f4e8c; }
.antwort table { border-collapse: collapse; width: 100%; font-size: 10.3pt; margin: 0.5mm 0 1.6mm 0; }
.antwort th { background: #1f4e8c; color: #fff; padding: 0.8mm 1.5mm; text-align: left; font-weight: bold; }
.antwort td { border: 0.5pt solid #9db3d6; padding: 0.8mm 1.5mm; vertical-align: top; }
.antwort td.k { background: #eaf1fb; font-weight: bold; color: #1f4e8c; white-space: nowrap; }
h2.bm { bookmark-level: 1; bookmark-state: closed; position: absolute; left: -999mm; font-size: 1pt; margin: 0; }
h3.bmq { bookmark-level: 2; position: absolute; left: -999mm; font-size: 1pt; margin: 0; }
"""


def absatz(a):
    """Blöcke durch Leerzeilen getrennt. Blöcke ohne eigenes Block-Element werden zu <p>."""
    out = []
    for b in re.split(r"\n\s*\n", a.strip()):
        b = b.strip()
        if not b:
            continue
        out.append(b if re.match(r"<(p|ul|ol|table|div)[\s>]", b) else f"<p>{b}</p>")
    return "".join(out)


teile, letztes = [], None
n = len(karten)
for i, k in enumerate(karten, 1):
    nr, kt = k["kap"]
    kap_txt = f"Kap. {nr} · {kt}" if nr else kt
    bm = ""
    if k["kap"] != letztes:
        bm = f'<h2 class="bm">{html.escape(nr + " " + kt)}</h2>'; letztes = k["kap"]
    teile.append(f"""
<div class="seite vorn">{bm}
  <div class="kopf"><span>{kap_txt}</span><span>{titel}</span></div>
  <h3 class="bmq">{k['f']}</h3>
  <div class="frage"><span>{k['f']}</span></div>
  <div class="fuss"><span>Karte {i} / {n}</span><span>umblättern → Antwort</span></div>
</div>
<div class="seite hinten">
  <div class="kopf"><span>Antwort · {kap_txt}</span><span>Karte {i} / {n}</span></div>
  <div class="fklein">{k['f']}</div>
  <div class="antwort">{absatz(k['a'])}</div>
</div>""")

doc = f"""<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><title>{titel}</title><style>{CSS}</style></head>
<body>{''.join(teile)}</body></html>"""
open(out, "w", encoding="utf-8").write(doc)
print(f"{n} Karten in {len({k['kap'] for k in karten})} Kapiteln → {out}")
