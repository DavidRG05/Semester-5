#!/usr/bin/env python3
"""Erzeugt reflexionsfragen.html (Fragen vorne, Lösungen hinten, gegenseitig verlinkt).

Aufruf:  python3 reflexionsfragen.py  →  danach render_pdf.sh reflexionsfragen.html <ziel.pdf>
Design: _kopf.html aus ../Quelle_QM (gleicher Stil wie die Zusammenfassung).
Fragen ergänzen: einfach einen Eintrag in KAPITEL anhängen (Frage, Antwort-HTML).
"""
from pathlib import Path

HIER = Path(__file__).resolve().parent
KOPF = HIER.parent / "Quelle_QM" / "_kopf.html"

# Quelle der Lösungen je Kapitel
Q_FOLIE = "Lösung laut Folie (Vorlesung)"
Q_EIGEN = "eigene Antworten (Antworten_K03_komplett.docx), ergänzt aus den Folien"
Q_ZUSF = "aus Folien und Zusammenfassung erarbeitet (keine offizielle Lösung)"

KAPITEL = [
 ("1", "Qualität, was ist das?", "K01, S. 38", Q_ZUSF, [
  ("Definieren Sie Qualität in einem Satz.",
   "<b>ISO 9000:2015:</b> Qualität ist der <b>Grad, in dem ein Satz inhärenter Merkmale</b> eines Objekts "
   "<b>Anforderungen erfüllt</b>.<br>Praxisformel: „Qualität ist, wenn der Kunde zurückkommt und nicht das Produkt.“"),
  ("Was versteht man unter der Beschaffenheit einer Einheit (Tätigkeit, Prozess, Produkt, Organisation, Person, System)?",
   "Die <b>Gesamtheit der inhärenten (innewohnenden) Merkmale</b> einer Einheit und der zugehörigen Merkmalswerte. "
   "Qualität kommt von lat. <i>qualis</i> = „wie beschaffen“."),
  ("Nennen Sie ein Beispiel für ein subjektives Qualitätsmerkmal.",
   "Design eines Autos, Aufmachung und Etikett einer Weinflasche. Solche Merkmale sind schwer zu messen und zu bewerten "
   "(Gegensatz: objektive Merkmale wie Länge, Durchmesser, Zugfestigkeit, Preis)."),
  ("Qualität ist (1) etwas Absolutes, (2) etwas Relatives, (3) objektiv, (4) subjektiv?",
   "<b>(2) relativ und (4) subjektiv.</b> Relativ: Qualität ist die Übereinstimmung (Konformität) mit Anforderungen, nichts Absolutes. "
   "Subjektiv: Sie wird unterschiedlich wahrgenommen („liegt im Auge des Betrachters“)."),
  ("In welchem Jahrhundert wurden FMEA, Six Sigma, TQM und das EFQM-Modell „erfunden“?",
   "Im <b>20. Jahrhundert</b>: FMEA in den 1960ern (Apollo), Six Sigma 1985 (Motorola), EFQM-Modell 1988, TQM in den 1990ern."),
  ("Was ist ein tayloristisches Produktionssystem, und welche Auswirkung hat es auf die Qualitätsaufgaben?",
   "Prozesssteuerung durch <b>starke Arbeitsteilung</b> in kleine Teilaufgaben, vom Management vorgegeben (Scientific Management, F. W. Taylor). "
   "Folgen: Produzieren und Kontrollieren sind getrennt, Fehler gehen nicht an die Verursacher zurück, Qualität entsteht nur durch "
   "<b>Endkontrolle</b> (viel Ausschuss und Nacharbeit), Mitarbeitende identifizieren sich kaum mit dem Ergebnis."),
  ("Aus welchen beiden Ländern kommen die meisten Pioniere und Vordenker des Qualitätsmanagements?",
   "Aus den <b>USA</b> und <b>Japan</b>."),
  ("Nennen Sie 2 Pioniere des Qualitätsmanagements mit Namen und was sie „erfunden“ haben.",
   "Zum Beispiel: <b>W. E. Deming</b>: 14 Punkte, PDCA-Zyklus · <b>K. Ishikawa</b>: Ursache-Wirkungs-Diagramm, Q7, Qualitätszirkel · "
   "<b>P. B. Crosby</b>: Null-Fehler-Konzept · <b>Y. Akao</b>: QFD · <b>N. Kano</b>: Kano-Modell · <b>W. A. Shewhart</b>: Qualitätsregelkarte."),
  ("Erläutern Sie kurz den Unterschied zwischen Qualitätskontrolle, Qualitätssicherung und Qualitätsmanagement.",
   "<b>QK:</b> Soll-Ist-Vergleich mit dem Ergebnis gut/schlecht. "
   "<b>QS:</b> alle flankierenden Maßnahmen, die Qualität aus Kundensicht erzeugen oder Mängeln vorbeugen, einschließlich QK. "
   "<b>QM:</b> Leiten und Lenken der <b>gesamten Organisation</b> bezüglich aller Aspekte der Qualität. Es gilt QK ⊂ QS ⊂ QM."),
 ]),
 ("2", "QM als unternehmerische Notwendigkeit", "K02, S. 65 (nur Fragen 1–9 mit Stern)", Q_ZUSF, [
  ("Beschreiben Sie das Qualität-Kosten-Zeit-Dreieck. Warum nannte man es früher „Spannungsdreieck“ und heute „Wirkungsdreieck“?",
   "Qualität, Kosten und Zeit sind die wesentlichen Erfolgsfaktoren eines Unternehmens. "
   "<b>Früher Spannungsdreieck:</b> Ein Ziel lässt sich nur zulasten der anderen verbessern (mehr Qualität = mehr Kosten und Zeit). "
   "<b>Heute Wirkungsdreieck:</b> Qualität (Excellence) ist das wichtigste Ziel. Hohe Qualität spart Zeit und Kosten, weil weniger "
   "nachgebessert werden muss und Prozesse reibungslos laufen."),
  ("Was besagt die „Zehnerregel“?",
   "Die Kosten der Nichtkonformität (Fehlerkosten) steigen mit <b>jeder Phase</b> des Produktlebenszyklus, in der ein Fehler nicht "
   "entdeckt und behoben wird, um den <b>Faktor 10</b> (z. B. 1 → 10 → 100 → 1000 von der Entwicklung bis zur Nutzung beim Kunden)."),
  ("Was ist ein interner Kunde?",
   "Jedes Mitglied der Organisation (Mitarbeitende oder Führungskraft), das auf ein anderes Mitglied (<b>interner Lieferant</b>) "
   "angewiesen ist und von ihm Leistungen empfängt."),
  ("Was verstehen Sie unter interner Kundenorientierung?",
   "Sie sorgt dafür, dass der <b>Kundenwunsch an die richtigen Stellen</b> im Unternehmen gelangt und dort erfolgreich berücksichtigt wird. "
   "Der Kundenwille muss korrekt übersetzt werden und tatsächlich ankommen. Jede Stelle behandelt die nachfolgende als ihren Kunden."),
  ("Nennen Sie zwei interne und zwei externe Kunden im Kontext Ihres Unternehmens.",
   "Eigene Beispiele einsetzen, z. B. <b>intern:</b> Montage als Kunde der Teilefertigung, Warenausgang als Kunde der Kommissionierung. "
   "<b>Extern:</b> Endkunde bzw. OEM, Händler oder Dienstleister."),
  ("Ergänzen Sie: „Interne Kundenorientierung ist die Voraussetzung für eine wirkungsvolle ____ Kundenorientierung.“",
   "<b>externe</b>"),
  ("Erläutern Sie das Kano-Modell (inkl. Skizze). Nennen Sie je ein Beispiel für Grundanforderungen, Leistungsanforderungen und Begeisterungseigenschaften.",
   "Kano beschreibt den Zusammenhang zwischen <b>Erfüllungsgrad</b> (x-Achse) und <b>Kundenzufriedenheit</b> (y-Achse). "
   "Skizze: Grundanforderungen als Kurve im unteren Bereich, Leistungsanforderungen als Gerade durch die Mitte, "
   "Begeisterungseigenschaften als Kurve im oberen Bereich.<br>"
   "<b>Grund:</b> wird vorausgesetzt, Fehlen macht stark unzufrieden (Heizung im Auto, sauberes Restaurant). "
   "<b>Leistung:</b> bewusst gefordert, Zufriedenheit steigt linear (Verbrauch, Qualität des Essens). "
   "<b>Begeisterung:</b> wird nicht erwartet, begeistert, Fehlen stört nicht (Head-up-Display, Gruß aus der Küche)."),
  ("Richtig oder falsch?<br>a) Werden Grundanforderungen und Begeisterungseigenschaften nicht erreicht, führt das zu starker Unzufriedenheit.<br>"
   "b) Im Laufe der Zeit werden Begeisterungseigenschaften zu Leistungs- und schließlich zu Grundanforderungen.<br>"
   "c) Kundenbindung ist nur durch die Erfüllung von Leistungsanforderungen möglich.",
   "a) <b>falsch:</b> Grund- und <b>Leistungs</b>anforderungen. b) <b>richtig</b> (z. B. Klimaanlage im Auto). "
   "c) <b>falsch:</b> Kundenbindung nur durch <b>Begeisterungseigenschaften</b>."),
  ("Was verstehen Sie unter einer Null-Fehler-Strategie?",
   "Von Philip Crosby (1960er) entwickelt: <b>fehlerfreie Produktion ohne Ausschuss</b>, sodass keine Nacharbeit nötig ist, schon ab der Entwicklung. "
   "Grundannahme: „Qualität kostet nichts.“ Teuer ist nicht die Qualität, sondern die Fehlerbehebung. "
   "In der Praxis (Null-Fehler-Philosophie): Fehler werden nicht hingenommen, die Fehlerrate wird per KVP schrittweise gesenkt."),
 ]),
 ("3", "QM-System", "K03, S. 42", Q_EIGEN, [
  ("Was ist ein Prozess?",
   "„Das, was zwischen Input und Output passiert.“ Ein Prozess wandelt <b>Eingaben (Inputs)</b> durch zusammenhängende Tätigkeiten in "
   "<b>Ergebnisse (Outputs)</b> um. Er hat Anfang und Ende, Auslöser, einen Verantwortlichen, Kunden, messbare Ziele (KPIs) und Verbesserungspotenzial."),
  ("Nennen Sie 2 mögliche Eingaben (Inputs) für Prozesse in Unternehmen.",
   "Kundenauftrag, Anforderungen an ein Produkt oder eine Dienstleistung (auch: Material, ungeprüfte Bauteile, Informationen)."),
  ("Nennen Sie 2 mögliche Ausgaben (Outputs) für Prozesse in Unternehmen.",
   "Erledigter Kundenauftrag, zufriedener Kunde (auch: fertiges Produkt, Prüfbericht)."),
  ("Wozu kann man das Turtle-Modell verwenden?",
   "Um einen Prozess zu <b>beschreiben und zu visualisieren</b>: Eingabe → Prozess → Ergebnis und die vier Leitfragen "
   "<b>Womit</b> (Mittel)? <b>Mit wem</b> (Personal)? <b>Wie</b> (Methoden, Anweisungen)? <b>Welche Indikatoren</b> (Kennzahlen, Ziele)?"),
  ("Was ist das Ziel jeder Geschäftsbeziehung?",
   "Der <b>zufriedengestellte Kunde</b>: nachhaltige Kundenzufriedenheit, Kundenbindung und Gewinn. "
   "Am Anfang steht immer der Kunde mit seiner Erwartungshaltung."),
  ("Was bedeutet Kaizen?",
   "Japanisch für „<b>Veränderung zum Besseren</b>“: die Philosophie der ständigen Verbesserung in kleinen Schritten "
   "(vgl. KVP und PDCA-Zyklus)."),
  ("Nennen Sie drei Prinzipien von Kaizen.",
   "Verbesserung in <b>kleinen Schritten</b> · aktive Beteiligung und Eigenverantwortung <b>aller</b> Mitarbeitenden · "
   "<b>keine Schuldzuweisung</b>, Fehler als Erfahrung nutzen (weitere: jede Schwachstelle ist behebbar, Transparenz, QM-Werkzeuge nutzen)."),
  ("Was ist das deutsche Pendant von Kaizen?",
   "<b>KVP</b>, der kontinuierliche Verbesserungsprozess."),
  ("Warum braucht ein Unternehmen ein QM-System?",
   "① <b>Vertrauen von Kunden</b> schaffen (Wettbewerbsvorteil, oft Voraussetzung für Ausschreibungen) · "
   "② <b>bessere Abläufe</b> und Dokumentation · ③ <b>Vertrauen in die eigenen Prozesse</b> (weniger Fehlleistung, Schnittstellenprobleme) · "
   "④ <b>Entlastung im Produkthaftungsfall</b> (Nachweis der Sorgfaltspflicht)."),
  ("Warum ist es sinnvoll, einen Prozess in einem Flussdiagramm darzustellen?",
   "Das Flussdiagramm macht den <b>Ablauf sichtbar</b>, dadurch werden Fehler, Schwachstellen und Schnittstellen leichter erkannt. "
   "Mit Standardsymbolen (Kasten = Tätigkeit, Raute = Entscheidung, Oval = Start/Ende) versteht es jeder gleich."),
  ("Definieren Sie Führungsprozesse, Leistungsprozesse und Unterstützungsprozesse.",
   "<b>Führungsprozesse</b> sichern den langfristigen Bestand der Organisation (Strategie, Personal, Finanzen). "
   "<b>Leistungsprozesse</b> dienen der direkten Leistungserbringung für den externen Kunden. "
   "<b>Unterstützungsprozesse</b> ermöglichen das Funktionieren aller anderen Prozesse, meist ohne Kontakt zum externen Kunden."),
  ("Nennen Sie jeweils zwei Führungs-, Leistungs- und Unterstützungsprozesse aus Ihrem Unternehmen.",
   "Eigene Antwort: <b>Führung:</b> Personal, Finanzen, KPIs festlegen · <b>Leistung:</b> Küche, Wand streichen, Bauteil drehen · "
   "<b>Unterstützung:</b> Hausmeister, Instandhaltung, QM."),
  ("Nennen Sie die 7 allgemeinen Grundsätze der ISO-9000er-Normenfamilie. Erläutern Sie zwei davon.",
   "Kundenorientierung · Führung · Engagement von Personen · prozessorientierter Ansatz · Verbesserung · "
   "faktengestützte Entscheidungsfindung · Beziehungsmanagement.<br>"
   "<b>Kundenorientierung:</b> Das Unternehmen richtet sich an den Anforderungen und Erwartungen der Kunden aus, um deren Zufriedenheit dauerhaft zu sichern. "
   "<b>Prozessorientierter Ansatz:</b> Ergebnisse werden effizienter erreicht, wenn Tätigkeiten als zusammenhängende Prozesse verstanden und gesteuert werden."),
  ("Welche Fehler kann man bei der Einführung eines QM-Systems machen? (mindestens drei)",
   "Fehlende Unterstützung und Vorbildfunktion der Geschäftsleitung · Mitarbeitende nicht eingebunden oder geschult · "
   "zu viel Bürokratie (System als Selbstzweck) · unklare Verantwortlichkeiten, Ziele, Zeitplan · nur für das Zertifikat eingeführt, nicht gelebt."),
  ("Wofür dient die ISO 9002?",
   "Heute ist die <b>ISO/TS 9002</b> ein <b>Leitfaden zur Anwendung der ISO 9001</b>. Sie ist eine technische Spezifikation, keine Norm, "
   "und hilft beim Aufbau eines QM-Systems nach ISO 9001. Die alte ISO 9002 (1994) war ein Darlegungsmodell ohne Entwicklung "
   "und Konstruktion und ging 2000 in der ISO 9001 auf."),
 ]),
 ("4", "Q-Werkzeuge und -Methoden", "K04, S. 107", Q_ZUSF, [
  ("Wofür dienen Q-Werkzeuge und -Methoden? Was ist die Motivation, sie einzusetzen?",
   "Sie helfen, Fehler <b>früh zu erkennen und zu vermeiden</b>, Ursachen systematisch zu finden und Prozesse zu verbessern. Ziel: "
   "ein Produkt, das den Kunden zufriedenstellt, mit angemessenem Aufwand und wirtschaftlich. <b>Motivation:</b> ca. 75 % der Fehler "
   "entstehen in Entwicklung und Planung, ca. 80 % werden aber erst in Fertigung, Prüfung oder beim Kunden behoben, wo es am teuersten ist (Zehnerregel)."),
  ("Richtig oder falsch? „Je später Fehler gefunden werden, umso geringer werden die Fehlerbehebungskosten.“",
   "<b>Falsch.</b> Je später ein Fehler gefunden wird, desto <b>höher</b> sind die Behebungskosten (Zehnerregel)."),
  ("Beschreiben Sie das Vier-Ohren-Modell von Friedemann Schulz von Thun. Was ist seine Grundaussage?",
   "Jede Äußerung enthält gleichzeitig <b>vier Botschaften</b>: <b>Sachinhalt</b> (worüber ich informiere), <b>Selbstkundgabe</b> "
   "(was ich von mir zeige), <b>Beziehungshinweis</b> (was ich von dir halte), <b>Appell</b> (was ich erreichen will). "
   "Der Empfänger hört mit „vier Ohren“. Grundaussage: Kommunikation ist nie nur sachlich. Entscheidend ist, was beim Empfänger ankommt."),
  ("Richtig oder falsch? „Sowohl Sender als auch Empfänger sind für die Qualität der Kommunikation verantwortlich.“",
   "<b>Richtig.</b> Der Sender muss sich eindeutig ausdrücken, der Empfänger muss nachfragen und Rückmeldung geben "
   "(erweitertes Sender-Empfänger-Modell mit Antwort/Rückfrage)."),
  ("Welches sind die 7 klassischen Q-Werkzeuge (Q7)?",
   "① Datensammelblatt/Strichliste · ② Histogramm · ③ Pareto-Diagramm · ④ Ishikawa-Diagramm · ⑤ Flussdiagramm · "
   "⑥ Korrelations-/Streudiagramm · ⑦ Qualitätsregelkarte."),
  ("Warum ist für das Verständnis des QM und den Einsatz der Q7 zunächst eine möglichst eindeutige Definition der Begriffe notwendig?",
   "Nur wenn alle Beteiligten unter einem Begriff dasselbe verstehen, gibt es keine Missverständnisse (Beispiel „Hornhaut“: Fuß oder Auge?). "
   "Die Q7 arbeiten mit Zahlen. Wer z. B. Fehler zählt, muss vorher <b>eindeutig definieren</b>, was als Fehler gilt, sonst sind die Daten wertlos."),
  ("Nennen Sie drei Q-Werkzeuge/-Methoden und beschreiben Sie kurz, wofür sie eingesetzt werden.",
   "Zum Beispiel <b>Pareto-Diagramm:</b> die wichtigsten Ursachen erkennen und priorisieren · <b>Ishikawa-Diagramm:</b> mögliche Ursachen "
   "eines Problems strukturiert sammeln (5M) · <b>Qualitätsregelkarte:</b> Prozess überwachen und rechtzeitig eingreifen · "
   "<b>8D-Report:</b> Reklamationen systematisch bearbeiten."),
  ("Beschreiben Sie die Elemente des 8D-Reports und erklären Sie, wofür er eingesetzt wird.",
   "D1 Team · D2 Problembeschreibung · D3 Sofortmaßnahmen · D4 Fehlerursachen · D5 geplante Abstellmaßnahmen · "
   "D6 Wirksamkeitsprüfung/eingeführte Maßnahmen · D7 Vorbeugung gegen Wiederholung · D8 Abschluss und Würdigung des Teams. "
   "<b>Einsatz:</b> Standardwerkzeug, um <b>Reklamationen</b> systematisch zu bearbeiten und zwischen Kunde und Lieferant auszutauschen (VDA-Band)."),
  ("Was versteht man unter dem „Gemba-Ansatz“?",
   "Gemba (jap.) = „Ort des Geschehens“, „Go &amp; See“: Informationen holt man <b>direkt am Ort der Wertschöpfung</b>, denn alle Probleme "
   "sind dort beobachtbar. Führungskräfte gehen regelmäßig vor Ort (<b>Gemba-Walk</b>): Thema wählen, Team einbeziehen, auf den Prozess "
   "statt auf Personen schauen, Beobachtungen dokumentieren, Ergebnisse nachverfolgen."),
  ("Inwiefern kann man sich bei der „5-Why-Methode“ verzetteln?",
   "Fragt man nicht gründlich genug, behandelt man nur <b>Symptome</b>. Fragt man in die falsche Richtung oder in komplexen Systemen mit "
   "Wechselwirkungen, führt die Kette <b>im Kreis</b>, verzweigt sich in viele Ursachen oder vereinfacht zu stark. "
   "Die Zahl 5 ist kein starres Ziel, man fragt bis zur Kernursache (root cause)."),
  ("Was ist ein Radar-Diagramm?",
   "Ein <b>kreisförmiges Vergleichsdiagramm</b> (auch Spinnennetz-, Netz- oder Polardiagramm): Achsen wie Radspeichen, die Werte werden zu "
   "einer Fläche verbunden. So lassen sich Profile vergleichen und auffällige Werte leicht erkennen."),
  ("Was ist das Ziel einer Pareto-Analyse?",
   "Die <b>wenigen wesentlichen Ursachen</b> von den vielen unwichtigen trennen (80/20-Regel: ca. 20 % der Ursachen bewirken ca. 80 % der "
   "Wirkung), damit man die Ressourcen dort einsetzt, wo sie am meisten bringen."),
  ("Wozu dient das Problemlöseblatt, und wo kann es eingesetzt werden?",
   "Es <b>verknüpft mehrere Q-Werkzeuge</b> und schreibt ihre Reihenfolge vor. So wird die Analyse erzwungen, bevor Maßnahmen beschlossen werden, "
   "und Maßnahmen bleiben im Fokus, bis ihre Wirkung belegt ist. Einsatz <b>firmenintern</b>, oft als A3-Blatt direkt in der Fertigung (Shopfloor)."),
  ("Wozu kann man ein 4Q-Blatt verwenden?",
   "Zur <b>schnellen, standardisierten Information des Managements</b> über ein Qualitätsproblem auf einer Seite (Beispiel Mercedes-Benz Powertrain)."),
 ]),
 ("5", "QM im Produktentstehungsprozess", "K05, S. 127", Q_FOLIE + " (K05, S. 130–131)", [
  ("Warum liegt der Hauptstellhebel für Produktqualität im PEP?",
   "<b>75 % der Fehler entstehen im PEP.</b> Sie dort zu vermeiden, ist auch aus Kostensicht am effizientesten: "
   "Fehler, die nicht gemacht werden, müssen nicht behoben werden."),
  ("Was verstehen Sie unter APQP?",
   "<b>Advanced Product Quality Planning:</b> ein strukturierter Entwicklungsprozess, der standardisierte Maßnahmen und Methoden zur "
   "Qualitätsplanung vereint. Fünf Phasen: Planung → Produktentwicklung → Prozessentwicklung → Produkt- und Prozessvalidierung → Rückmeldung und Korrektur."),
  ("Nennen Sie mindestens drei Werkzeuge, die im PEP zur Anwendung kommen.",
   "APQP, QFD, DoE, FMEA, Design for Six Sigma, Lastenheft/Pflichtenheft (außerdem Design Review, PPF)."),
  ("QFD ist eine umfassende Planungs- und Kommunikationsmethode. Was sind die Ziele des QFD?",
   "QFD setzt <b>Kundenwünsche in technische Merkmale</b> eines Produkts um. Ziel: Das fertige Produkt soll möglichst treffsicher den "
   "Erwartungen der Kunden entsprechen und zugleich <b>wirtschaftlich</b> herstellbar sein (inkl. Einhaltung von Zeit- und Kostenplänen)."),
  ("Erläutern Sie die wesentlichen Unterschiede zwischen Lastenheft und Pflichtenheft.",
   "<b>Lastenheft</b> (Auftraggeber): Anforderungen des Kunden, beschreibt das <b>WAS</b> und <b>WOFÜR</b>. "
   "<b>Pflichtenheft</b> (Auftragnehmer): enthält das Lastenheft und beschreibt die Umsetzung, also das <b>WIE</b> und <b>WOMIT</b>. Es ist umfangreicher."),
  ("Was sind die Ziele einer FMEA? Was wird im Rahmen einer FMEA bewertet?",
   "<b>Ziele:</b> Risiken früh reduzieren, Funktionssicherheit steigern, kürzere Entwicklungszeiten, Entlastung im Produkthaftungsfall, Wissensbasis aufbauen. "
   "<b>Bewertet</b> werden jeweils mit 1–10: <b>Bedeutung (B)</b>, <b>Auftreten (A)</b>, <b>Entdeckung (E)</b>."),
  ("Wann ist eine Zuverlässigkeits- und Sicherheitsplanung ratsam?",
   "Wenn bei Ausfällen <b>hohe Kosten oder gefährliche Situationen</b> zu erwarten sind. Dann sollte man das Langzeitverhalten im Betrieb "
   "(Inbetriebnahme bis Stilllegung) nicht dem Zufall überlassen."),
  ("Nennen Sie drei Phasen im PEP, nach denen ein Design Review stattfinden sollte.",
   "Festlegung der Spezifikation · Abschluss Vorentwicklung · Abschluss Konstruktion · Fertigstellung Prototyp · Ende der Nullserie."),
  ("Was wird mit einer freigegebenen PPF bestätigt?",
   "① Das Serienprodukt entspricht den Anforderungen. ② Die Fertigungslinien sind im Serienstatus und liefern in der Taktzeit prozesssicher "
   "konforme Produkte. ③ Alle Subkomponenten sind freigegeben. ④ Normen und Gesetze sind eingehalten. ⑤ Die Nachweisdokumentation liegt vor."),
  ("Nennen Sie je einen Vor- und zwei Nachteile parallel arbeitender Entwicklungsteams.",
   "<b>+</b> schneller (kürzere Entwicklungszeit), ggf. frühe Bindung eines Lieferanten (ESI). "
   "<b>−</b> höherer Abstimmungsaufwand · bei Fehlschlägen teurer (bei ESI außerdem: Serienpreis noch nicht kalkulierbar)."),
 ]),
 ("9", "ISO 9001 (Zwischenfragen)", "K09, S. 82–83", Q_ZUSF, [
  ("Erläutern Sie die einzelnen Teile/Begriffe der Normbezeichnung DIN EN ISO 9001 : 2015-11.",
   "<b>DIN</b> Deutsches Institut für Normung · <b>EN</b> Europäische Norm · <b>ISO</b> Internationale Organisation für Normung · "
   "<b>9001</b> Name (Nummer) der Norm · <b>2015</b> Erscheinungsjahr · <b>11</b> Erscheinungsmonat."),
  ("Richtig oder falsch: Die ISO 9001 ist branchenübergreifend anwendbar.",
   "<b>Richtig.</b> Sie ist ein allgemeiner, branchenunabhängiger Anforderungskatalog und zertifizierbar."),
  ("Richtig oder falsch: Alle Aktivitäten in einem prozessorientierten Ansatz gem. ISO 9001 starten beim Unternehmen und haben das Ziel, Zufriedenheit im Unternehmen zu erzeugen.",
   "<b>Falsch.</b> Sie starten beim <b>Kunden</b> (Anforderungen) und haben das Ziel <b>Kundenzufriedenheit</b>."),
  ("Erläutern Sie den PDCA-Zyklus. Wozu dient er?",
   "<b>Plan</b> (Ist-Zustand untersuchen, Verbesserung planen) → <b>Do</b> (umsetzen) → <b>Check</b> (Wirkung prüfen) → <b>Act</b> "
   "(auswerten, standardisieren, neuen Zyklus starten). Er dient der <b>ständigen Verbesserung</b>. In der ISO 9001 bilden Kap. 4–6 Plan, "
   "7–8 Do, 9 Check und 10 Act, mit der Führung (5) im Zentrum."),
  ("Welche der 10 Kapitel der ISO 9001:2015 sind für eine Zertifizierung relevant?",
   "Die Kapitel <b>4–10</b>. Kapitel 1–3 (Anwendungsbereich, Verweisungen, Begriffe) enthalten keine Anforderungen."),
  ("Was sind interessierte Parteien eines Unternehmens? Nennen Sie drei interessierte Parteien Ihres Unternehmens.",
   "Alle, die <b>Erwartungen an das Unternehmen</b> haben und für das QMS relevant sind: Kunden (Produktqualität), Mitarbeitende "
   "(Qualität des Arbeitslebens), Anteilseigner (nachhaltiges Wachstum), Lieferanten/Partner (Partnerschaft), Gesellschaft (Umweltschutz)."),
  ("Kapitel 5 der ISO 9001 betrifft die Führung. Nennen Sie drei Aufgaben der Führung (= oberste Leitung).",
   "Qualitätspolitik und Q-Ziele festlegen und kommunizieren · prozessorientiertes und risikobasiertes Denken fördern · "
   "Ressourcen bereitstellen · Kunden- und gesetzliche Anforderungen erfüllen · Kundenzufriedenheit verbessern."),
  ("Was bedeutet Delegieren?",
   "Übertragen von <b>Aufgabe + Befugnis + Verantwortung</b>. Befugnis (Rechte) und Verantwortung (Pflicht) müssen im Gleichgewicht sein."),
  ("Was sind Risiken im Kontext der ISO 9001, Kapitel 6 (Planung)? Nennen Sie zwei Beispiele.",
   "Risiko = <b>Auswirkung von Unsicherheit</b> (negativ, Chancen = positiv). Sie müssen identifiziert und ihr Umgang geplant werden. "
   "Beispiele: Anlaufprobleme, Datensicherheit, demografischer Wandel, kürzere Produktzyklen."),
  ("Was versteht man unter einer Qualitätspolitik? Warum ist sie notwendig?",
   "Aus der Unternehmensstrategie abgeleitete <b>Grundsätze zur Qualität</b> (Teil der Unternehmenspolitik). Sie ist nötig, weil sie den "
   "<b>Rahmen für die Q-Ziele</b> setzt, allen Orientierung gibt und die Verpflichtung zur Erfüllung der Anforderungen festschreibt. "
   "Die ISO 9001 (5.2) fordert sie: festgelegt, dokumentiert, intern bekannt."),
  ("Wie müssen Q-Ziele sein bzw. was bedeutet SMART im Zusammenhang mit Q-Zielen?",
   "<b>S</b>pezifisch · <b>M</b>essbar · <b>A</b>usführbar · <b>R</b>ealistisch · <b>T</b>erminiert."),
  ("Was versteht man unter „Bewusstsein“ im Rahmen von Kapitel 7 (Unterstützung)?",
   "Die Mitarbeitenden kennen die <b>Qualitätspolitik</b>, die <b>Q-Ziele</b>, ihren <b>eigenen Beitrag</b> zur Wirksamkeit des QMS und die "
   "<b>Folgen bei Nichterfüllung</b> der Anforderungen."),
  ("Ist ein QM-Handbuch in der ISO 9001:2015 gefordert?",
   "<b>Nein</b>, nicht mehr zwingend. Gefordert ist „dokumentierte Information“, die Form ist frei (meist im Intranet)."),
 ]),
]

CSS = """
<style>
  .fr { display: flex; gap: 6pt; margin: 3pt 0; page-break-inside: avoid; font-size: 10pt; }
  .fr .nr { flex: 0 0 26pt; font-weight: bold; color: var(--blue); }
  .fr .tx { flex: 1; }
  a.zl { color: var(--red); text-decoration: none; font-size: 8.5pt; white-space: nowrap; }
  a.zl::after { content: " (S. " target-counter(attr(href), page) ")"; }
  .lo { border-left: 2.5pt solid var(--blue); padding: 1pt 0 1pt 8pt; margin: 7pt 0; page-break-inside: avoid; }
  .lo .kf { font-weight: bold; color: var(--blue); font-size: 9.5pt; }
  .lo .an { margin-top: 2pt; }
  .quelle { color: var(--grey); font-size: 8.5pt; font-style: italic; margin: 0 0 4pt 0; }
  .neu { page-break-before: always; }
</style>
</head>"""


def main():
    kopf = KOPF.read_text(encoding="utf-8")
    kopf = kopf.replace("Zusammenfassung Kapitel {{KAPITEL}}", "Reflexionsfragen ★")
    kopf = kopf.replace("<title>Qualitätsmanagement – Zusammenfassung</title>", "<title>QM – Reflexionsfragen</title>")
    kopf = kopf.replace("</head>", CSS, 1)
    n = sum(len(k[4]) for k in KAPITEL)
    t = [kopf]
    t.append('<h1>Qualitätsmanagement – Reflexionsfragen ★</h1>')
    t.append(f'<div class="subtitle">{n} Fragen mit blauem Stern (Eingrenzung, Stand 24.11.2026) · '
             'vorne die Fragen, hinten die Lösungen · <span style="color:#b3261e">→ Lösung</span> springt zur Antwort, '
             '<span style="color:#b3261e">↑ Frage</span> zurück zur Frage</div>')
    t.append('<p class="note">Kap. 7, 10 und 11 fehlen noch (Eingrenzung steht aus). Bei K02 tragen nur die Fragen 1–9 einen Stern.</p>')
    t.append('<h2>Fragen</h2>')
    for kap, titel, folie, _, fragen in KAPITEL:
        t.append(f'<h3>Kapitel {kap} · {titel}</h3>')
        t.append(f'<p class="quelle">Folie {folie}</p>')
        for i, (f, _a) in enumerate(fragen, 1):
            nr = f"{kap}.{i}"
            t.append(f'<div class="fr" id="f-{kap}-{i}"><span class="nr">{nr}</span>'
                     f'<span class="tx">{f} <a class="zl" href="#l-{kap}-{i}">→ Lösung</a></span></div>')
    t.append('<h2 class="neu">Lösungen</h2>')
    for kap, titel, folie, quelle, fragen in KAPITEL:
        t.append(f'<h3>Kapitel {kap} · {titel}</h3>')
        t.append(f'<p class="quelle">Lösungen: {quelle}</p>')
        for i, (f, a) in enumerate(fragen, 1):
            nr = f"{kap}.{i}"
            t.append(f'<div class="lo" id="l-{kap}-{i}"><div class="kf">{nr} {f} '
                     f'<a class="zl" href="#f-{kap}-{i}">↑ Frage</a></div><div class="an">{a}</div></div>')
    t.append('</body>\n</html>\n')
    out = HIER / "reflexionsfragen.html"
    out.write_text("\n".join(t), encoding="utf-8")
    print(f"{out}  ({n} Fragen)")


if __name__ == "__main__":
    main()
