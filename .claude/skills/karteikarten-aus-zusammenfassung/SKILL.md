---
name: karteikarten-aus-zusammenfassung
description: Erstellt Lern-Karteikarten (PDF für GoodNotes mit Vorder-/Rückseite und CSV für Anki/Quizlet) aus einer bestehenden Zusammenfassung im Design der Skills handschrift-zu-druckschrift und skript-zusammenfassung. Zieht Definitionen automatisch heraus, ergänzt Gegenüberstellungen, Abläufe, Formeln und Rechenaufgaben und überspringt nicht klausurrelevante Inhalte. Verwenden bei "erstelle Karteikarten aus der Zusammenfassung", "mach Lernkarten zu Kapitel X", "Karteikarten für Anki", "ergänze die Karteikarten um Kapitel Y" oder "Karteikarten aus den Reflexionsfragen".
---

# Karteikarten aus einer Zusammenfassung

Ergebnis:
- `Karteikarten_<Thema>.pdf`: je Karte 2 Seiten A6 quer. Vorne steht die Frage, umblättern zeigt die Antwort. Die PDF-Gliederung ist Kapitel > Fragen.
- `Karteikarten_<Thema>.csv`: Klartext mit den Spalten Frage, Antwort und Kapitel.
- `Karteikarten_<Thema>_Anki.csv`: mit HTML-Formatierung, das Kapitel ist als Tag gesetzt.

**Design und Build kommen aus dem Skill `handschrift-zu-druckschrift`** (`karteikarten.py`, `karteikarten.sh`,
`karten_csv.py`). Diese Dateien nicht kopieren oder ändern.

```bash
SK="<dieser Skill-Ordner>/scripts"                                  # kapitel_text.py, karten_check.py
H="<dieser Skill-Ordner>/../handschrift-zu-druckschrift/scripts"    # Build (gemeinsam genutzt)
```

## Token sparen: Grundregeln
1. **Die Zusammenfassung nie als PDF rendern.** Den Text aus den Kapiteldateien mit `kapitel_text.py` holen:
   ohne SVG, ohne Quellenzeilen, mit Markierungen für Definitionen, Merksätze, Tabellen, Karten und Schritte.
2. **Zuerst nur die Definitionen ansehen** (`--nur-def`). Den Volltext nur für die Kapitel lesen, die gerade dran sind
   (`--kap 7,10`).
3. **Vor dem Bauen `karten_check.py` laufen lassen** und dann nur die gemeldeten Karten kürzen.
4. **Bei der Sichtkontrolle nur Stichproben ansehen:** 4–6 Antwortseiten mit Tabellen oder Formeln, als Montage.

## Ablauf

### 1. Quelle und Stand klären
- Quellordner: `<Fach>/Selbststudium/Quelle_<Thema>/` mit `kapitel/NN_*.html`.
  - Im Repo `DavidRG05/Semester-5` liegt er unter `<Fach>/Selbststudium/Quelle_<Thema>`.
  - Fehlt er dort, die Kapiteldateien aus Google Drive laden (`download_file_content`).
- Karten-Datei: `Quelle_<Thema>/karteikarten/karten.txt`.
  - Gibt es sie schon, **nur neue Kapitel anhängen** und bestehende Karten nicht neu schreiben.
  - Die alte PDF/CSV-Version kommt ins Archiv (siehe 5.).
- Eingrenzung beachten: Kapitel oder Abschnitte mit `nicht klausurrelevant` weglassen.
  - Ist ein Kapitel noch nicht eingegrenzt, trotzdem aufnehmen und im Kapiteltitel kennzeichnen, z. B. `# 7 QM in der Produktion (noch nicht eingegrenzt)`.

```bash
python3 $SK/kapitel_text.py "Quelle_<Thema>" --nur-def          # Definitionen aller Kapitel
python3 $SK/kapitel_text.py "Quelle_<Thema>" --kap 1,2          # Volltext ausgewählter Kapitel
```

### 2. Karten schreiben (`karteikarten/karten.txt`)
Format: `# Nr Titel` (Kapitel), `F: Frage` (eine Zeile, `<br>` für Umbrüche erlaubt), `A: Antwort` (darf mehrere Zeilen
haben, Leerzeile = neuer Absatz), `%` = Kommentar.

Erlaubte Bausteine in Antworten:
- `<b>` für Schlüsselbegriffe, `<span class="r">Merke:</span>` für rote Hervorhebung
- `<span class="f">Formel</span>` für eine abgesetzte Formelzeile
- `<ul><li>…` für Aufzählungen
- `<table><tr><td class="k">Begriff</td><td>…</td></tr></table>` für Gegenüberstellungen, die Kopfspalte ist blau

**Welche Karten:** etwa 8–20 je Kapitel, je nach Umfang.
- **Jede Definition** (`[DEF …]`) wird eine Karte: „Was ist X?“
  - Verwandte Begriffe auf einer Karte gegenüberstellen, z. B. „QK vs. QS vs. QM?“, „Produkthaftung vs. deliktische Haftung?“
- **Tabellen und Kästen** aus der Zusammenfassung werden Vergleichskarten.
- **Abläufe** (`[SCHRITT]`, nummerierte Listen) werden Karten wie „Nenne die Schritte von …“.
- **Merksätze** (`[MERKE]`) werden Warum-Fragen.
- **Formeln:** eine Karte zur Formel und **mindestens eine Rechenaufgabe mit vollständigem Lösungsweg** je Kapitel mit Formeln.
  - Beispielwerte aus der Zusammenfassung nehmen. Eigene Zahlen nur, wenn das Ergebnis klar nachrechenbar ist.
- **Zahlen und Fakten**, die in der Klausur gefragt werden können (75 %/80 %, Faktor 10, ±3σ …), bekommen eigene Karten.
- **Keine Karten** für Beispiele aus Firmen, Anekdoten, Geschichte, Quellenangaben oder Übungsaufgaben ohne Lösung.

**Wie formulieren:**
- Die Frage steht vorne und muss allein verständlich sein (kein „siehe oben“). Kapitelbezug geht über den Kartenkopf.
- Antworten knapp halten. Faustregel: höchstens ca. 550 Zeichen oder ca. 6 Tabellenzeilen bzw. Listenpunkte.
  - Tabellen mit mehr als 3 Spalten vermeiden. Lieber 2×2 als Spaltenpaare (Begriff | Erklärung | Begriff | Erklärung).
- Inhalt nur aus der Zusammenfassung bzw. dem Skript übernehmen, nichts dazuerfinden.
- Die Sprache passt zur Zusammenfassung: Deutsch, eigene kurze Sätze.

### 3. Prüfen und bauen
```bash
python3 $SK/karten_check.py "Quelle_<Thema>/karteikarten/karten.txt"       # Hinweise LANG/FRAGE/FEHLT beheben
bash $H/karteikarten.sh "Quelle_<Thema>/karteikarten/karten.txt" "<ziel>/Karteikarten_<Thema>.pdf" "<Fachtitel>"
python3 $H/karten_csv.py "Quelle_<Thema>/karteikarten/karten.txt" "<ziel>/Karteikarten_<Thema>"
```
`karteikarten.sh` muss „OK: N Karten, 2N Seiten“ melden. Sonst ist eine Antwort zu lang: Das Skript nennt die erste
Abweichung, diese Karte kürzen oder teilen.

Sichtkontrolle mit Stichproben, nur Antwortseiten (gerade Seiten = 2 × Kartennummer):
```bash
for k in 12 40 77; do pdftoppm -r 50 -png -f $((2*k)) -l $((2*k)) Karteikarten_<Thema>.pdf <scratch>/kz; done
montage <scratch>/kz-*.png -tile 3x -geometry +4+4 <scratch>/kz.png
```

### 4. Variante: Karteikarten aus Reflexionsfragen
- Liegen Fragen und Lösungen schon als Datenquelle vor, z. B. `<Fach>/Selbststudium/Reflexionsfragen/reflexionsfragen.py`, die `karten.txt` daraus **erzeugen** statt abschreiben (`karten_erzeugen.py`).
- So bleiben Fragen-PDF und Karten gleich.

### 5. Speichern und Abschluss
- **Repo:** `karten.txt` committen und pushen. `_karten.html` ist generiert und steht in `.gitignore`.
- **Google Drive:** PDF und beide CSV-Dateien nach `<Fach>/Selbststudium/` hochladen.
  - Gibt es dort schon eine ältere Version, sie **nicht löschen**.
  - Stattdessen nach `Selbststudium/Archiv/` verschieben, den Namen um das Datum ergänzen (Regel aus `CLAUDE.md`).
  - Lässt sich eine Datei mangels Rechten nicht verschieben, sie stehen lassen und dem Nutzer melden.
- Ist der Nutzer per Remote unterwegs, die PDF mit SendUserFile schicken.
- Bericht an den Nutzer:
  - Anzahl Karten je Kapitel
  - weggelassene Inhalte (nicht klausurrelevant)
  - noch nicht eingegrenzte Kapitel
  - Rechenaufgaben
  - Ablageorte und Import-Hinweis: Anki-CSV mit „Datei → Importieren“, Felder Frage/Antwort, Tags aus Spalte 3

## Stolpersteine
- `karteikarten.py` setzt die Frage ohne Escaping ein. `<`, `>` und `&` in Fragen deshalb als `&lt;`, `&gt;`, `&amp;` schreiben.
- Eine sehr lange Frage (über ca. 230 Zeichen) läuft auf der Vorderseite über. Teilaufgaben wie a), b), c) mit `<br>` umbrechen.
- `kapitel_text.py` erkennt Kästen über `class="box"`. Verschachtelte `<div>` in einem Kasten werden abgeschnitten.
  Fehlt dadurch etwas, den betreffenden Abschnitt gezielt in der HTML-Datei nachlesen.
