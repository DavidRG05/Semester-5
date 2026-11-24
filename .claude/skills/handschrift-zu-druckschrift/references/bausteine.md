# Bausteine für Abbildungen

**Zuerst prüfen, ob ein CSS-Baustein reicht.** Er ist kürzer als SVG, also günstiger, und bricht sauber um.
SVG nur für echte Diagramme. Jeweils **nur die passende Datei** aus `svg/` lesen, nicht alle.

## CSS-Bausteine (in `assets/vorlage.html` definiert)

| Klasse | Wofür | Muster |
|---|---|---|
| `.cards` / `.card` + `.hd` / `.bd` + `.bar` | Varianten oder Fälle nebeneinander, jeweils mit Kopf in Farbe und Balken für den Grad | `<div class="cards"><div class="card" style="border-color:#2e7d5b"><div class="hd" style="background:#2e7d5b">Titel</div><div class="bd"><p>…</p><div class="bar"><span style="width:100%;background:#2e7d5b"></span></div><p class="lvl">Ergebnis</p></div></div>…</div>` |
| `.steps` / `.step` + `.nr` | nummerierte Schritte mit Pfeilen | `<div class="steps"><div class="step"><span class="nr">1</span><b>Titel</b><br><small>Zusatz</small></div><div class="sarr">→</div>…</div>` |
| `.chain` (+ `.t`, `.h`, `.arr`) | einfache Kette A → B → C mit Kopfzeile | siehe Vorlage |
| `.box`, `.box.red` | Definition bzw. Merksatz | siehe Vorlage |
| Tabelle mit `td.k` | Gegenüberstellung | siehe Vorlage |

## SVG-Vorlagen (`references/svg/`)

| Datei | Inhalt |
|---|---|
| `achsendiagramm_grenzkurve.svg` | 2 Achsen, Bézier-Grenzkurve, Zonen (akzeptabel/Gefahr), Punkte |
| `skala_zonen_marker.svg` | Balken mit 3 Farbzonen, Marker oben, Reduzierungspfeile unten |
| `flussdiagramm_ja_nein.svg` | Start, Boxen, Rauten, Ja-Sammelleitung, farbige Rückpfeile |
| `baum_risikograph.svg` | Verzweigungsbaum S → F → P mit Ergebnisspalte (PL a–e) |
| `kette_systemgrenze.svg` | 3 Boxen, mittlere in gestrichelter Systemgrenze |
| `nummerierte_schritte.svg` | 4 Boxen mit Nummernkreis (Alternative: CSS `.steps`) |
| `kaskade_fehler.svg` | Elemente mit ⊗-Fehlersymbolen dazwischen |
| `signalkette_fehlerstellen.svg` | Signalkette mit Energieversorgung und **nummerierten Fehlerstellen**, zusammen mit `.cards` verwenden |

## Regeln für SVG
- Breite höchstens 680 px, `viewBox` = `width`/`height`.
- Jede `<marker>`-ID darf im **gesamten Dokument** nur einmal vorkommen, also pro Kapitel eigene IDs vergeben (z. B. `k9a`, `k9b`).
- Farben: Blau `#1f4e8c` / `#eaf1fb`, Grün `#2e7d5b` / `#e3f1ea`, Orange `#e08a1e` / `#fdf1e0`, Rot `#b3261e` / `#fbe5e3`, Grau `#555` / `#e2e2e2`.
- Schrift 9–13 px. Beschriftungen nie auf Linien oder Kreise legen.
- Kein JavaScript (WeasyPrint). Kurven als Bézier-Pfad.
