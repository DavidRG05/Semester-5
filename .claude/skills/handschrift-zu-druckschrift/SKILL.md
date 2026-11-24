---
name: handschrift-zu-druckschrift
description: Wandelt eine Lern-Zusammenfassung als PDF, die teils getippt und teils handschriftlich ist (z. B. GoodNotes/iPad-Export), in ein durchgehend getipptes PDF um oder hängt neue handschriftliche Kapitel an eine bestehende getippte Zusammenfassung an. Abbildungen werden leserlich neu gezeichnet. Verwenden, wenn der Nutzer sagt "wandle das Handschriftliche in Druckschrift um", "füge Kapitel X zur Zusammenfassung hinzu", "mach meine Notizen leserlich" oder eine Zusammenfassung mit handschriftlichen Seiten abgibt.
---

# Handschrift → Druckschrift (Zusammenfassungen)

Ergebnis: ein getipptes PDF im festen Stil (Times, blaue Kapitel, rote Zwischenüberschriften, Tabellen mit blauem Kopf),
erzeugt aus einem **Quellordner mit einer Datei pro Kapitel**. Originaldateien werden nie verändert.
Skripte liegen in `scripts/` (relativ zu diesem Skill-Ordner).

## Token sparen: Grundregeln
1. **Nur Neues schreiben.** Pro Kapitel eine Datei `kapitel/NN_name.html`. Bestehende Kapitel weder lesen noch neu schreiben.
   Korrekturen per Edit in genau der betroffenen Kapiteldatei.
2. **Nur handschriftliche Seiten ansehen.** `analyse_pdf.sh` rendert nur diese (130 dpi). Getippte Seiten nicht öffnen,
   der Stil steckt schon in `_kopf.html`.
3. **Skripte nicht rendern, sondern im Text-Index nachschlagen** (`skripte/teilN.txt`). Folien nur rendern, wenn sie im
   Index unter „fast ohne Text“ stehen und der Inhalt gebraucht wird.
4. **Bei der Kontrolle nur die neuen Seiten ansehen** (`preview.sh … "ab:<Kapitelüberschrift>"`), für Details einen Ausschnitt.
5. **CSS-Bausteine vor SVG.** Erst in `references/bausteine.md` schauen, dann gezielt **eine** Datei aus `references/svg/` lesen.

## Ordnerstruktur je Fach
```
<Fach>/Selbststudium/
  Zusammenfassung_<Thema>_Kap1-N.pdf     ← Ergebnis
  Quelle_<Thema>/
    _kopf.html            CSS + <body>; {{KAPITEL}} in der Fußzeile wird automatisch ersetzt
    _fuss.html
    kapitel/00_titel.html, 01_….html, …  ← eine Datei pro Kapitel (NN = Kapitelnummer im Skript)
    img/                  Bilder
    skripte/teilN.txt, teilN_kapitel.txt ← Text-Index der Vorlesungsskripte
    _gesamt.html          wird von build.sh erzeugt, nicht bearbeiten
```
Gibt es noch keinen Quellordner: `assets/quelle_vorlage/` kopieren und Titel/Fußzeile in `_kopf.html` und `00_titel.html` anpassen.
Hat der Nutzer einen eigenen getippten Stil: einmalig `analyse_pdf.sh … --alle --farben`, Farben in `_kopf.html` übernehmen.

## Ablauf

### 1. Handschrift analysieren
```bash
bash scripts/analyse_pdf.sh "<upload.pdf>" "<scratch>/analyse"
```
Zeigt pro Seite: getippt / gemischt / Handschrift, rendert nur gemischte und handschriftliche Seiten nach `pages/`,
extrahiert eingebettete Bilder nach `img/`. Diese Seitenbilder mit Read ansehen, **maßgeblich ist das Bild**
(die iOS-Texterkennung in `text.txt` ist oft falsch). Bei „gemischt“ auf Randnotizen achten.

### 2. Transkribieren
- Inhalt treu übernehmen, Sprache glätten (Rechtschreibung, `↳` in Sätze oder Aufzählungen umwandeln).
- `#N` = Kapitelnummer des Skripts → `<h2>N&nbsp; Titel</h2>` in `kapitel/NN_name.html`.
- „Def. [X]:“ → `.box`. Spalten-Gegenüberstellung → Tabelle mit `td.k`. Merksatz → `.box.red`.
- Unleserliches nicht raten, sondern im Abschlussbericht nennen.

### 3. Notiz-Aufträge ausführen („hier einfügen S. 184–187“, „X aus QM ergänzen“)
```bash
cat Quelle_<Thema>/skripte/teil1_kapitel.txt                 # welche Seiten gehören zu § N?
bash scripts/skript_seiten.sh Quelle_<Thema>/skripte/teil1.txt 184 187
```
Fehlt der Index: einmalig `bash scripts/skript_index.sh "<skript.pdf>" Quelle_<Thema>/skripte teilN` (kopiert lokal, ca. 10 s).
Weicht die Seitenangabe des Nutzers ab, die inhaltlich passende Seite nehmen und das melden.
Quelle unter dem Abschnitt angeben: `<p class="src">Quelle: Skript Teil 1, § 8, S. 184–187</p>`.

### 4. Abbildungen und Gestaltung
- **Vorlieben des Nutzers (aus seinen Korrekturen):**
  - **Weniger Text, mehr visuell.** Fließtext-Absätze mit mehr als ca. 4 Zeilen in Grafik, `.cards`, `.steps` oder Tabelle
    umwandeln. Zu jedem Abschnitt mit Aufbau oder Ablauf eine kleine Skizze (z. B. Maschine mit Schutztür, Hierarchie
    System → Teilsystem → Element, Luft- vs. Kriechstrecke, µC + Watchdog).
  - **Jeder Fachbegriff, der definiert wird, bekommt einen `.box`-Definitionskasten** („Definition X: …“), auch wenn er im
    Skript nur in einem Aufzählungspunkt steht.
  - **Kernaussagen, die eine ganze Kette betreffen,** als `.box.red` Merksatz betonen.
  - Lange Aufzählungen (z. B. „Tabellen gibt es für A, B, C …“) durch eine **kurze Übersichtstabelle** ersetzen.
  - **Glossar** aller Definitionen und Begriffe als `kapitel/90_glossar.html` (alphabetisch, Spalte Kap.) pflegen und bei
    jedem neuen Kapitel ergänzen. Dateien 90–99 sind Anhang und erscheinen nicht in der Fußzeile.
  - **Glossar-Links wie Wikipedia/Obsidian** macht `build.sh` automatisch (`scripts/verlinken.py`): Es sucht die Definitionsstelle
    jedes Glossarbegriffs, verlinkt Begriff und Seitenzahl im Glossar dorthin und verlinkt im Text das erste Vorkommen je
    Kapitel (gepunktet unterstrichen). Nur die Build-Ausgabe prüfen: `✗` = nicht gefunden, `?` = unsichere Stelle. Korrektur
    im Glossar-`<tr>` per `data-such="A|B"` (andere Suchwörter) oder `data-ziel="Text"`, oder an der richtigen Stelle im
    Kapitel `id="g-<begriff>"` setzen (hat Vorrang). Die CSS-Klassen `a.gl`, `a.gg`, `a.gs` stehen in `_kopf.html`.
  - Keine weißen Lücken durch Bilder mit Leerraum: solche Grafiken als kompaktes SVG neu zeichnen.
- Beispiele lieber als „**wo** passiert der Fehler → **welches** Verhalten folgt“ zeigen
  (Signalkette mit nummerierten Fehlerstellen + farbige `.cards` mit Balken), **nicht** als reines Architekturbild plus Tabelle.
  Farben konsequent: Grün = gut/volle Funktion, Orange = eingeschränkt, Rot = gestoppt/Gefahr, Blau = neutral.
- Handskizzen und unscharfe Screenshots neu zeichnen. Fotos und Logos dürfen als Bild bleiben.
- Fachlich prüfen (z. B. PL-Zuordnung nach ISO 13849-1). Eigene Ergänzungen im Bericht als solche kennzeichnen.
- SVG-Marker-IDs pro Kapitel eindeutig benennen (z. B. `k9a`).

### 5. Bauen und prüfen
```bash
bash scripts/build.sh "Quelle_<Thema>" "<Ziel>/Zusammenfassung_<Thema>_Kap1-N.pdf"
bash scripts/preview.sh "<Ziel>/…pdf" "<scratch>/p" "ab:<Überschrift des neuen Kapitels>"
```
`build.sh` setzt die Kapitel zusammen, trägt die Kapitelliste in die Fußzeile ein, verlinkt das Glossar und rendert mit WeasyPrint.
Die PDF-Gliederung für GoodNotes/PDF-Reader entsteht automatisch aus den Überschriften (CSS `bookmark-level` in `_kopf.html`:
h2 = Kapitel, eingeklappt; h3 = Abschnitte; h1/h4 nicht). Ältere Quellordner ohne diese Regel: Block aus der Vorlage übernehmen.
WeasyPrint läuft
(venv unter `~/.cache/handschrift-skill/venv`, wird bei Bedarf angelegt). Die neuen Seiten ansehen: überlappende
Beschriftungen, Text über dem Rand, Lücken. Details per Ausschnitt:
`pdftoppm -r 150 -png -f N -l N -x X -y Y -W B -H H datei.pdf ausschnitt`.

### 6. Abschluss
- Dateiname nennt den Kapitelstand (`…_Kap1-9.pdf`). Eine ältere Version (`…_Kap1-8.pdf`) nur nach Rückfrage löschen.
- Ist der Nutzer per Remote unterwegs, das PDF mit SendUserFile schicken.
- Bericht: was transkribiert wurde, ausgeführte Notiz-Aufträge (mit Seite), Abweichungen, eigene Ergänzungen, Unleserliches.

## Karteikarten aus der Zusammenfassung
Für GoodNotes: je Karte 2 Seiten A6 quer (Vorderseite Frage, umblättern = Antwort), gleiches Design, PDF-Gliederung
Kapitel > Fragen. Quelle ist eine Textdatei `Quelle_<Thema>/karteikarten/karten.txt` (`# N Titel`, `F: …`, `A: …`, HTML erlaubt,
Leerzeile = Absatz, Klassen `.f` Formel, `.r` rot, `td.k` Kopfspalte).
```bash
bash scripts/karteikarten.sh "Quelle_<Thema>/karteikarten/karten.txt" "<Ziel>/Karteikarten_<Thema>.pdf" "<Fachtitel>"
```
- Inhalt kompakt aus den Kapiteln ziehen (Tags/SVG weg, nur Text lesen), nicht die PDF rendern.
- Pro Kapitel alle Definitionen, Gegenüberstellungen, Formeln und eine Rechenaufgabe mit Lösung. Nicht klausurrelevante Kapitel weglassen.
- Das Skript meldet, wenn eine Antwort nicht auf eine Seite passt (Seitenzahl ≠ 2 × Karten). Neue Kapitel: Karten nur anhängen.
- CSV für Karteikarten-Programme aus derselben Datei:
  `python3 scripts/karten_csv.py "Quelle_<Thema>/karteikarten/karten.txt" "<Ziel>/Karteikarten_<Thema>"` →
  `…csv` (Klartext, Frage/Antwort/Kapitel, UTF-8 mit BOM) und `…_Anki.csv` (HTML mit Inline-Stil, Kapitel als Tag).

## Kommentare des Nutzers in einer fertigen Zusammenfassung umsetzen
Der Nutzer schreibt oft per iPad Korrekturen in ein von uns erzeugtes PDF. Dann **nicht** alle Seiten ansehen, sondern:
```bash
bash scripts/kommentare_finden.sh "<kommentiert.pdf>" "<unser Original.pdf>" "<scratch>/kom"
```
Das Skript vergleicht Seite für Seite mit unserem Original und speichert nur die kommentierten Ausschnitte
(`kommentar-SS.png`). Diese lesen, Kommentare in der jeweiligen Kapiteldatei per Edit umsetzen, neu bauen und
nur die geänderten Seiten prüfen. Typische Kommentare: „Definition“ (→ `.box`), „betonen“ (→ `.box.red`),
„Skizze/Bild ergänzen“ (→ SVG), „Lücke entfernen“, „weniger Text, mehr visuell“, „Übersicht (kurz)“.

## Bekannte Stolpersteine
- Google Drive (rclone-Mount): `pdftotext`/`find` direkt auf großen Dateien hängen. Immer erst lokal kopieren (machen die Skripte).
- Kein Chromium/LaTeX auf dem System, `pip` nicht global → WeasyPrint in venv (macht `render_pdf.sh`).
- WeasyPrint: kein JavaScript. Flexbox funktioniert, Kurven als Bézier-Pfad.
- `page-break-inside: avoid` kann Lücken am Seitenende erzeugen. Das ist akzeptabel, besser als zerrissene Grafiken.
