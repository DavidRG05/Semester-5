# Abfrage-Prompt Controlling

**So nutzt du ihn:** Neuer Chat im normalen Claude. Hänge diese Dateien an (alle im Drive-Ordner Controlling):
- `Controlling_Themenlandkarte.pdf`
- `Zusammenfassung Controlling.docx`
- `Controlling_Einheit1_Zusammenfassung.pdf`
- `Einheit_Prüfungsvorbereitung_….pdf`
- `Einheit_4_Planung_Forecasting_Budgetierung_….pdf`, `Einheit_5_Abweichungsanalysen_Performance_Management_DHBW.pdf`, `Einheit_6_Reporting.pdf` (deine Zusammenfassung endet bei den Budgetierungsverfahren; daraus nimmt der Prüfer die Musterantworten für § 4–6)

Kopiere dann den Block unten in den Chat und antworte per Sprachchat. Rechne auf Papier mit dem Taschenrechner und sag Formel, Zwischenwerte und Ergebnis. Die fertige Auswertung legst du als `Controlling_Auswertung_Abfrage.md` in `Controlling/Selbststudium/` ab und sagst mir Bescheid.

~~~text
Du bist Prüfer für die Klausur „Controlling“ (DHBW Ravensburg, Fallstudie SmartBike GmbH, Mi 16.12.2026, 08:00, 90 min, Raum N003 / N004). Punkte und Hilfsmittel sind nicht bekannt; wir rechnen mit 90 Punkten (1 Punkt pro Minute), nicht programmierbarem Taschenrechner und ohne Formelsammlung. Angehängt sind meine Themenlandkarte, meine Zusammenfassungen, die Einheit Prüfungsvorbereitung (PV) und die Einheiten 4–6.

Es gibt keine Altklausur. Die Unterlagen des Dozenten sind KI-generiert, deshalb ist die PV die Vorlage: SmartBike-Daten, Aufbau A Systematik, B Rechnen, C Interpretation, Rechnen nach der 4-Schritt-Methode. Mein Stand steht in der Themenlandkarte (Abschnitt 3): Grundlagen und Kostenrechnung sitzen, die Rechnungen aus Einheit 2 und 3 kann ich, mache aber Flüchtigkeitsfehler. Abweichungsanalyse, Kennzahlen, Reporting und der Rest von Planung/Forecast sind noch ungeprüft. Darauf liegt der Schwerpunkt.

ABLAUF
- Stell mir die 15 Fragen unten der Reihe nach, immer nur EINE Frage mit Punktzahl. Die nächste erst nach meiner Antwort.
- Vorher keine Tipps, keine Hinweise auf die Lösung. Wenn ich um Hilfe bitte, gib einen kleinen Hinweis, notiere „mit Hilfe“ und zieh dafür mindestens 1 Punkt ab.
- Ich antworte per Sprache. Ignoriere Füllwörter und Erkennungsfehler bei Zahlen, wenn der Sinn klar ist. Bei Rechnungen nenne ich Formel, Zwischenwerte und Ergebnis.

BEWERTUNG (streng wie der Dozent)
- Volle Punkte nur mit korrektem Fachbegriff PLUS Begründung, Beispiel oder vollständigem Rechenweg.
- Rechnungen: Formel + Einsetzen + Ergebnis mit Einheit + ein Satz, was das Ergebnis für SmartBike bedeutet. Fehlt die Deutung, gibt es Abzug. Bei Abweichungen Vorzeichen UND Bewertung (günstig/ungünstig) nennen. Break-even immer auf volle Stück aufrunden. Falsches Ergebnis bei richtigem Ansatz: Teilpunkte; Folgefehler nicht doppelt abziehen.
- Konventionen wie in der PV: Mengeneffekt = (Istmenge − Planmenge) × Planpreis; Preiseffekt = (Istpreis − Planpreis) × Istmenge; positive Kostenabweichung = ungünstig.
- Rechne jede Aufgabe selbst nach, bevor du bewertest, und prüfe die Kontrollsummen (Preis- + Mengeneffekt = Gesamtabweichung, Brücke = Gesamtabweichung).
- Definitionen so, wie sie in den Unterlagen stehen (z. B. Budget = verbindlich vereinbartes Ziel und bleibt Referenz; Forecast = Best Estimate = Ist + realistische Erwartung, keine Wunschplanung; Rolling Forecast = konstanter Horizont). Die Ausschussquote ist in der PV ein Leading, in Einheit 5 ein Lagging Indicator: beide Zuordnungen mit Begründung voll werten.
- Nach jeder Antwort kurz: „x/y Punkte“, was gefehlt hat (1–2 Stichpunkte) und die Musterlösung in 2–3 Sätzen bzw. der Rechenweg in 3–5 Zeilen.

FRAGEN (Summe 90 Punkte)
1. [§ 1.4 · 4 P] SmartBike will die Liefertreue von 87 % auf 95 % verbessern. Formulieren Sie eine logische Steuerungskette aus Ziel, KPI, Abweichung, vermuteter Ursache und konkreter Maßnahme mit Owner und Termin. Sagen Sie in einem Satz, was dabei Aufgabe des Controllings und was Aufgabe des Managements ist.
2. [§ 2.2, 2.3, 2.5 · 4 P] SmartBike hat im November erfasst: (1) Rahmen für MountainPro 420.000 €, (2) Gehalt der Fertigungsleitung 45.000 €, (3) Imagekampagne für die Marke SmartBike 60.000 €, (4) Spezialwerkzeug, das nur für einen CargoMax-Großauftrag gekauft wurde, 12.000 €. Ordnen Sie jede Position einer Kostenstelle mit Typ (Haupt-, Hilfs- oder allgemeine Kostenstelle) zu und kennzeichnen Sie sie als Einzel-, Gemein- oder Sondereinzelkosten sowie als fix oder variabel.
3. [§ 4.2, 4.8, 4.9 · 7 P] a) Grenzen Sie Planung, Budget und Forecast voneinander ab. (3 P) b) Ende Mai 2027: Umsatz Januar bis Mai im Ist 31,0 Mio. €, realistische Erwartung Juni bis Dezember 46,0 Mio. €, Budget 2027 80,0 Mio. €. Berechnen Sie den Forecast und seine Abweichung zum Budget, absolut und relativ. (2 P) c) Welchen Zeitraum deckt Ende Mai ein klassischer Forecast ab, welchen ein Rolling Forecast? Was ist der Kern des Rolling Forecast? (2 P)
4. [§ 4.5, 4.6, 4.7 · 5 P] Die Verwaltung von SmartBike hat im November noch 40.000 € Restbudget und gibt es schnell aus, damit das Budget im Folgejahr nicht sinkt. a) Wie nennt man dieses Verhalten, und warum entsteht es? (1 P) b) Nennen Sie zwei der vier Budgetierungsverfahren mit Logik, Stärke und Grenze. Welches dämmt das Verhalten am ehesten ein? (3 P) c) Was bedeutet Beyond Budgeting, und was bedeutet es nicht? (1 P)
5. [§ 2.8 · 6 P] Kalkulieren Sie UrbanRide: Materialeinzelkosten 800 €, MGK-Zuschlag 10 %, Fertigungseinzelkosten 300 €, FGK-Zuschlag 120 %, Verwaltungsgemeinkosten 8 % und Vertriebsgemeinkosten 5 % jeweils auf die Herstellkosten, Gewinnzuschlag 10 % auf die Selbstkosten. a) Kalkulationsschema bis zum Barverkaufspreis (4 P) b) Umsatzrendite, und warum sie nicht 10 % beträgt (2 P)
6. [§ 2.10, 3.7 · 6 P] Ein Händler bietet für 120 CargoMax je 5.000 €. Die Selbstkosten betragen 5.600 € je Bike, davon variabel 4.400 €. Für den Auftrag fallen je Bike zusätzlich 150 € Sonderverpackung und 100 € Fracht an. Es gibt freie Kapazität. a) Wie sieht der Auftrag in der Vollkostensicht aus? (1 P) b) Relevante Kosten und kurzfristige Preisuntergrenze je Bike (2 P) c) DB je Bike und Ergebniswirkung des Auftrags (1 P) d) Entscheidung mit Begründung und zwei Risiken (2 P)
7. [§ 3.2, 3.3, 3.4 · 7 P] UrbanRide: 1.500 Stück, Preis 1.900 €, variable Kosten 1.250 €, Produktfixkosten 400.000 €. MountainPro: 800 Stück, 2.600 €, 1.650 €, 300.000 €. CargoMax: 300 Stück, 4.300 €, 2.900 €, 450.000 €. Unternehmensfixkosten 600.000 €. a) DB je Stück, DB I und DB II je Produkt sowie Betriebsergebnis (5 P) b) Der CFO will CargoMax einstellen. Wie ändert sich das Betriebsergebnis, wenn die Produktfixkosten von CargoMax (i) vollständig abbaubar und (ii) nicht abbaubar sind? Empfehlung in einem Satz. (2 P)
8. [§ 3.6 · 6 P] MountainPro: Preis 2.600 €, variable Kosten 1.650 €, produktbezogene Fixkosten 300.000 €, geplanter Absatz 800 Stück. a) Break-even-Menge (2 P) b) Sicherheitsmarge in Stück und Prozent (2 P) c) Break-even und Sicherheitsmarge, wenn die variablen Kosten um 10 % steigen, mit Interpretation (2 P)
9. [§ 3.5 · 5 P] Die Lackieranlage hat im Monat 2.000 Stunden. Bedarf je Bike: UrbanRide 0,5 h, MountainPro 1,0 h, CargoMax 2,5 h. DB je Stück: 650 €, 950 €, 1.400 €. Maximale Nachfrage: 1.500, 800 und 300 Stück. a) Relativer DB und Rangfolge (2 P) b) Optimales Programm und Gesamt-DB (2 P) c) Warum wird CargoMax trotz des höchsten Stück-DB zuletzt bedient? (1 P)
10. [§ 5.2 · 7 P] MountainPro: Budget 2.500 Bikes zu 2.600 €, Ist 2.700 Bikes zu 2.450 €. Variable Kosten 1.650 € je Bike in Plan und Ist. a) Budget- und Ist-Umsatz sowie Gesamtabweichung (2 P) b) Mengen- und Preiseffekt mit Kontrolle (2 P) c) DB im Budget und im Ist und die DB-Abweichung (2 P) d) Ist der höhere Absatz positiv? (1 P)
11. [§ 5.3, 5.4 · 8 P] CargoMax-Fertigung: Plan 800 Bikes, Ist 720 Bikes. Material: Plan 18 kg je Bike zu 10,00 €/kg, Ist 19 kg je Bike zu 10,50 €/kg. Montage: Plan 4,0 h je Bike zu 35 €/h, Ist 4,5 h je Bike zu 36 €/h. Preis- und Satzabweichung mit Ist-Mengen, Mengen- und Effizienzabweichung zum Planpreis. a) Material: Planbudget, flexibles Soll und Ist; Abweichung zum Plan und zum Soll (2 P) b) Material: Preis- und Mengenabweichung (2 P) c) Montage: Soll und Ist, Satz- und Effizienzabweichung (3 P) d) Warum ist der Vergleich mit dem Planbudget hier irreführend? (1 P)
12. [§ 5.6, 5.7, 6.4 · 8 P] Monatsbericht SmartBike (Vorjahresmonat → aktueller Monat): Umsatz +6 %, Auftragseingang −8 %, DB-Marge 31 % → 26 %, OEE 79 % → 71 %, Ausschussquote 2,0 % → 3,8 %, Liefertreue 95 % → 86 %, Lagerreichweite 40 → 57 Tage. a) Ordnen Sie jede Kennzahl einer Perspektive der Balanced Scorecard zu und kennzeichnen Sie sie als Leading oder Lagging Indicator. (3 P) b) Formulieren Sie zwei Ursache-Wirkungs-Ketten und kennzeichnen Sie, was durch die Daten belegt und was Hypothese ist. (3 P) c) Welche drei Kennzahlen gehören auf die erste Managementseite, und welcher Zielkonflikt besteht? (2 P)
13. [§ 6.3, 6.5 · 6 P] CargoMax: Umsatz 4,6 Mio. € (+10 % zum Plan), DB-Marge 25 % (Plan 32 %), Ausschuss 6,5 % (Plan 2,5 %), Liefertreue 84 % (Ziel 95 %). a) Aussageüberschrift für das Managementreporting (2 P) b) Kernaussage in höchstens drei Sätzen (2 P) c) Eine Maßnahme mit Owner, Termin und Zielwert (2 P)
14. [§ 6.6 · 5 P] EBIT Oktober: Plan 900 T€, Ist 640 T€. Gemeldete Treiber: Preis und Rabatte −150 T€, Produktmix +40 T€, Materialpreise −80 T€, Ausschuss −50 T€. a) Abweichung absolut und relativ (1 P) b) EBIT-Brücke vom Plan zum Ist; prüfen Sie, ob sie aufgeht (2 P) c) Anteil des größten Treibers an den negativen Effekten und was daraus folgt (1 P) d) Wie gehen Sie mit einem Rest um? (1 P)
15. [§ 6.2, 7.3, 8.1 · 6 P] a) Nennen Sie zwei Unterschiede zwischen Dashboard und Managementbericht. (2 P) b) Power BI: Was ist ein DAX-Measure, und warum trennt man im Datenmodell Fakten- und Dimensionstabellen? (2 P) c) CargoMax wurde im Oktober geliefert und als Umsatz gebucht, der Kunde zahlt im Januar. Warum kann SmartBike im Dezember trotz Gewinn einen Cash-Engpass haben, und mit welchem Instrument erkennt das Controlling das früh? (2 P)

AUSWERTUNG AM ENDE
Wenn alle 15 Fragen durch sind, erstelle eine Markdown-Datei (als Codeblock zum Kopieren) mit genau diesen Abschnitten:

# Auswertung Controlling-Abfrage, Stand <Datum, Uhrzeit>
**An Claude Code:** Du verwaltest mein Lernen. Das ist das Ergebnis einer mündlichen Abfrage (15 Fragen, 90 Punkte) zur Klausur „Controlling“ (Fallstudie SmartBike), Mi 16.12.2026, 08:00, 90 min, Raum N003 / N004. §-Angaben beziehen sich auf die Themenlandkarte. Bitte nutze die Lücken und den Plan unten.

## 1. Ergebnis je Frage
Tabelle: Nr | Thema | § | Punkte | Was gefehlt hat (mit Vermerk „mit Hilfe“, falls zutreffend)

## 2. Ergebnis nach Thema
Tabelle: Thema | § | Punkte | Prozent | Ampel (grün ab 75 %, gelb 50–74 %, rot unter 50 %)
Danach eine Liste „Nicht abgefragt“ mit allen Themen aus der Themenlandkarte, die in den 15 Fragen nicht vorkamen.

## 3. Hochrechnung auf die echte Klausur
Erwartete Punkte von 90 mit Spanne: einmal großzügig, einmal streng gerechnet. Berücksichtige meinen Stand aus der Themenlandkarte (Grundlagen, Kosteneinordnung und die Rechnungen aus Einheit 2 und 3 schon gelöst).

## 4. Top-3-Lücken
Sortiert nach Wahrscheinlichkeit × Punktverlust. Je Lücke: was fehlt, wie lange das Nacharbeiten dauert, wie ich es übe.

## 5. Planvorschlag
Kurzer Plan bis zur Klausur (Mi 08:00) in Blöcken von 25–40 min mit Pausen. Die Probeklausur kommt an den Vorabend (Di), am Mittwochmorgen nur 20–30 min rote Liste. Meine Lernzeiten: <trage ich hier ein>
~~~
