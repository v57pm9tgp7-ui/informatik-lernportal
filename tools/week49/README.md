# Woche 49 – Word-Werkstatt 1

`dist/woche49.html` ist der veröffentlichte Einstieg. Startseite und Wochenverzeichnis verweisen darauf. Bestehende Wochen, Zugriff, Cloud-Synchronisation und Lehrpersonenbereich bleiben erhalten.

## Inhalte bearbeiten

- `workcards.py`: Lernziele, Handlungen, Bildvergleiche und Selbsttests für P1–P7. `steps.json` liefert Zeiten, Problemhilfen und Videoausschnitte.
- `choices.py`: Themenwahl, Material und Wahlkarten. `lesson.template.html` enthält Übersicht, Beispielansicht, Abgabe und allgemeine Hilfe.
- `guides.py` und `make_topic_guides.py`: sichtbare Klickhilfen, themenspezifische Listenauswahl, Bildnachweise, Teams-Abgabe. Unter «Hilfe» stehen die Quellen der UI-Ausschnitte.
- `make_visuals.py`: Erzeugt die Vergleichsbilder aus Dokumenten und schneidet bei Bedarf die Word-Originalaufnahmen zu.
- `optional.json`: Wahlaufgaben W1–W6, inklusive kopierbarem HTML-Beispielsatz.
- `materials.py`: vier Ausgangstexte, eigene Vorlage, Bildvergleich, Fehlerdatei und Lösungsbeispiel. Die fünf Startdateien beginnen mit Times New Roman 13 und einfachem Zeilenabstand.
- `media-sources.json`: Originalquellen, Urheber, Lizenzen und Herkunft der Original-Screenshot-Ausschnitte.
- `folder.py` zeigt die Ablage Schul-OneDrive › Informatik › Textverarbeitung › Woche 49.
- `dist/assets/week49/board.js` zeigt denselben Arbeitsstand im Portal und in der Werkstatt. Die V1-Häkchen bleiben gültig, die Startmarkierung und der Ordnercheck liegen im selben kontobezogenen Speicher.
- `src/week49-downloads.mjs` setzt Download-Header für das Material. Neue Materialdateien dort registrieren und mit `node --test tests/week49-downloads.mjs` prüfen.
- `dist/assets/week49/lesson.css` und `lesson.js`: Darstellung, Navigation und lokale Selbsteinschätzung.

Nach Textänderungen `python tools/week49/build.py` ausführen. DOCX mit python-docx erzeugen: `python tools/week49/materials.py --image dist/assets/week49/media/smartphone-fotografieren.jpg`. Die PNG-Beispielseite separat aus dem fertigen Beispiel-DOCX rendern und visuell prüfen.

## Abgabe

Teams-Aufgabentitel: **Woche 49 · Word: Text und Bild gestalten**. Pflichtdatei: `Word_KW49_Nachname_Vorname.docx`. Die PDF aus W6 bleibt als Wahlübung im Wochenordner. Die Website erstellt keine Teams-Aufgabe und meldet keine Abgabe. Die Lehrperson legt die Aufgabe mit ihrem Termin in Teams an.

Die Häkchen werden lokal pro Schulmail und Browser gespeichert, ohne automatische Auswertung des Dokuments. Sie gehören nicht zur zentralen Fortschrittsauswertung der früheren Workshops.

## Prüfung vor Veröffentlichung

- `npm test`: Struktur, interne Links und bestehende Portalbestandteile.
- `node --check dist/assets/week49/lesson.js` und `git diff --check`.
- Browser: Themenwahl, Schrittwechsel, Selbsteinschätzung, Wiederherstellung nach Neuladen, Hilfen sowie 390/680px-Ansicht. Kein horizontaler Seitenüberlauf nach Korrektur der Schrittnavigation.
- Alle acht DOCX wurden gerendert und jede Seite visuell geprüft; jeweils eine A4-Seite. Das Beispiel verwendet echte Formatvorlagen, eine echte Liste und OOXML-Textumbruch mit Absatzbindung.
- Videoquellen und Kapitelgrenzen geprüft. Der Testbrowser konnte die eingebettete Wiedergabe nicht zuverlässig anzeigen; daher direkte Zeitlinks und vollständige Textalternativen. Wiedergabe im Schulnetz wurde nicht getestet.

Die Windows-Word-App der Lehrperson war nicht direkt erreichbar. Verwendet wurden die bereitgestellten Originalaufnahmen und Microsoft-Dokumentation. Die Beispiel-PNG zeigt eine gerenderte Dokumentseite, keine rekonstruierte Word-Bedienoberfläche.
