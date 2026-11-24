---
name: skript-zusammenfassung
description: Erstellt Lern-Zusammenfassungen direkt aus Vorlesungsskripten (PDF-Foliensätze) im festen Design des Skills handschrift-zu-druckschrift und hängt sie kapitelweise an eine bestehende Zusammenfassung an oder legt eine neue an. Berücksichtigt handschriftliche Anmerkungen des Nutzers im Skript (z. B. "kommt nicht in der Klausur dran"). Verwenden bei "fasse Kapitel X aus dem Skript zusammen", "erstelle eine Zusammenfassung aus Teil 2", "mach die Zusammenfassung für § 9 bis § 12" oder "welche Kapitel fehlen noch in meiner Zusammenfassung?".
---

# Zusammenfassung aus dem Skript

Ergebnis: neue Kapiteldateien `kapitel/NN_name.html` im Quellordner einer Zusammenfassung, daraus ein PDF.
**Design, Vorlage, Bausteine und Build kommen immer aus dem Skill `handschrift-zu-druckschrift`.** Nichts davon
kopieren oder verändern, damit beide Skills dasselbe Aussehen behalten.

```bash
SK="<dieser Skill-Ordner>/scripts"                          # eigene Hilfsskripte
H="<dieser Skill-Ordner>/../handschrift-zu-druckschrift"    # Design + Build (gemeinsam genutzt)
```
Aus H werden genutzt: `assets/quelle_vorlage/` (neuer Quellordner), `references/bausteine.md` + `references/svg/`,
`scripts/build.sh`, `scripts/preview.sh`, `scripts/skript_index.sh`, `scripts/skript_seiten.sh`.
Die Darstellungs-Vorlieben in `H/SKILL.md` (Abschnitt Abbildungen) gelten auch hier.

## Token sparen: Grundregeln
1. **Text vor Bild.** Folieninhalt aus dem Text-Index lesen (`skript_seiten.sh`). Folien nur ansehen, wenn sie
   Bild-Folien sind oder Notizen des Nutzers tragen, und dann als Kacheln (`folien_kacheln.sh`, 6 Folien je Bild).
2. **Pro Kapitel eine Datei.** Bestehende Kapitel nicht lesen oder neu schreiben.
3. **Große Kapitel abschnittsweise lesen** (z. B. 20 Seiten pro Abruf) und gleich zusammenfassen.
4. **Nur die neuen Seiten prüfen** (`preview.sh … "ab:<Überschrift>"`).

## Ablauf

### 1. Ziel und Stand klären
- Fach, Skriptteil und Kapitel aus der Anfrage ableiten. Quellordner: `<Fach>/Selbststudium/Quelle_<Thema>/`.
  Gibt es keinen: `H/assets/quelle_vorlage/` dorthin kopieren und Titel/Fußzeile anpassen.
- Text-Index anlegen, falls `Quelle_<Thema>/skripte/teilN.txt` fehlt:
  `bash H/scripts/skript_index.sh "<skript.pdf>" "Quelle_<Thema>/skripte" teilN`
- Überblick: `bash SK/status.sh "Quelle_<Thema>"` zeigt vorhandene (✓) und fehlende Kapitel mit Seitenbereich.
- **Bestehende Kapitel nie überschreiben** (sie stammen oft aus der Handschrift des Nutzers). Soll ein vorhandenes Kapitel
  ergänzt werden, nur gezielt per Edit ergänzen und das melden.

### 2. Folien sichten
```bash
bash SK/folien_check.sh "<skript.pdf>" <von> <bis>
```
Zeigt pro Folie: Textzeilen, **Notiz des Nutzers (JA/-)**, Titel, `[Bild-Folie]`. Danach:
- Alle Folien mit Notiz = JA als Kacheln ansehen: `bash SK/folien_kacheln.sh "<skript.pdf>" "<scratch>" 188 190 …`
  - **Durchgestrichen oder „kommt nicht in der Klausur dran“** → Kapitel bzw. Abschnitt nur als Kurzüberblick
    (2–4 Sätze) aufnehmen und mit `<span class="tag">nicht klausurrelevant</span>` markieren. Nicht ausarbeiten.
  - Markierungen, Ausrufezeichen, „wichtig“ → Inhalt hervorheben (`.box.red` oder fett).
  - Eigene Erklärungen des Nutzers (z. B. Beispiel aus der Vorlesung) → übernehmen, sie sind oft das Wertvollste.
- Bild-Folien nur ansehen, wenn ihr Inhalt fürs Verständnis nötig ist (Diagramme, Tabellen als Bild).
- Videos und reine Titelfolien überspringen.

### 3. Text lesen und verdichten
```bash
bash H/scripts/skript_seiten.sh "Quelle_<Thema>/skripte/teilN.txt" <von> <bis>
```
Verdichtungsregeln:
- **Umfang:** etwa 1 A4-Seite je 10–15 inhaltlicher Folien. Wiederholte Folien (gleicher Titel, nur Animation) einmal.
- **Gliederung:** `<h2>N&nbsp; Titel</h2>` mit der Kapitelnummer des Skripts (§ N), darunter `<h3>` je Folien-Thema.
- **Bausteine:** Definitionen → `.box`. Gegenüberstellungen → Tabelle mit `td.k`. Abläufe → `.steps` oder Flussdiagramm.
  Varianten/Fälle → `.cards`. Merksätze → `.box.red`. Formeln → `.formula`. Normen/Paragraphen → kurze Tabelle.
- **Sprache:** eigene, knappe Sätze statt Folien-Stichpunkte abzuschreiben. Gesetzes- oder Normzitate nur kurz und
  sinngemäß, längere Wortzitate vermeiden.
- **Beispiele** aus dem Skript behalten (sie helfen in der Klausur), aber auf das Wesentliche kürzen.
- **Visuell statt Fließtext** (ausdrücklicher Wunsch des Nutzers): pro Kapitel mehrere Skizzen, `.cards` und `.steps`.
  Kein Absatz länger als ca. 4 Zeilen. Jeder definierte Begriff in einen `.box`-Definitionskasten.
- **Glossar ergänzen:** neue Begriffe in `kapitel/90_glossar.html` alphabetisch nachtragen (Spalte Kap.). Die Links zur
  Definitionsstelle setzt `build.sh` automatisch. Meldet der Build `✗`/`?` für einen Begriff, wie in `H/SKILL.md` beschrieben korrigieren.
- **Quellenangabe** am Ende jedes Abschnitts: `<p class="src">Quelle: Skript Teil N, § X, S. a–b</p>`.
- Eigene Ergänzungen, die nicht im Skript stehen, sparsam einsetzen und im Bericht nennen.

### 4. Abbildungen
- Zuerst `H/references/bausteine.md` lesen, dann gezielt **eine** passende SVG-Vorlage aus `H/references/svg/`.
- Diagramme aus Folien neu zeichnen, nicht als Screenshot übernehmen.
- Fotos und Produktbilder dürfen übernommen werden:
  `bash SK/folien_bilder.sh "<skript.pdf>" "Quelle_<Thema>/img/kNN" <von> <bis>` und nur die passenden behalten
  (in `img/kNN/` liegen lassen, als `img/kNN/b-185-004.png` einbinden, nicht benötigte löschen).
- SVG-Marker-IDs pro Kapitel eindeutig benennen (z. B. `k9a`).

### 5. Bauen und prüfen
```bash
bash H/scripts/build.sh "Quelle_<Thema>" "<Ziel>/Zusammenfassung_<Thema>_Kap<Liste>.pdf"
bash H/scripts/preview.sh "<Ziel>/…pdf" "<scratch>/p" "ab:<Überschrift des ersten neuen Kapitels>"
```
Neue Seiten ansehen (Überlappungen, Ränder, Lücken), korrigieren, neu bauen. Hat sich durch neue Kapitel der Dateiname
geändert, die ältere PDF-Version nur nach Rückfrage löschen.

### 6. Abschluss
- Ist der Nutzer per Remote unterwegs, das PDF mit SendUserFile schicken.
- Bericht an den Nutzer:
  - welche Kapitel/Seiten zusammengefasst wurden (mit Seitenbereich)
  - was wegen „nicht klausurrelevant“ nur kurz aufgenommen wurde
  - welche Notizen des Nutzers eingearbeitet wurden
  - übersprungene Folien (Videos, unlesbare Bild-Folien) und eigene Ergänzungen

## Stolpersteine
- Skripte auf Google Drive: alle `SK`-Skripte arbeiten über eine lokale Kopie in `~/.cache/skript-zusammenfassung/`.
  Nie `pdftotext`/`pdftoppm` direkt auf große Drive-PDFs ohne Kopie anwenden.
- Der Index ordnet Seiten über die Folienkopfzeile „§ N …“ zu. Überschneidende Bereiche (z. B. § 5 bis S. 142, § 6 ab S. 139)
  entstehen durch Rückverweise. Im Zweifel `folien_check.sh` für den Grenzbereich nutzen.
- Notizen werden über die iOS-Handschrift-Schriften erkannt. Reine Textmarker-Hervorhebungen ohne Schrift erkennt das
  Skript nicht. Sie fallen erst beim Ansehen der Kacheln auf.
