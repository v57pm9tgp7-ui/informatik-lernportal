"""Guided work cards for the desktop Word workshop. Built into the static page."""

from html import escape


# Each numbered action is complete enough to follow with the guides closed.
# Help indexes point to the matching, existing troubleshooting entries in steps.json.
CARDS = {
    "P1": {
        "title": 'Die Arbeitsdatei aus OneDrive in Word öffnen',
        "goal": 'Ihre Dateien liegen in Ihrem eigenen Schul-OneDrive. Sie bearbeiten die benannte Cloud-Datei in der Word-App.',
        "actions": [
            ('Öffnen Sie auf <b>microsoft365.com</b> Ihr Schul-OneDrive. Gehen Sie in den Ordner <b>Woche 49</b>.', [
                'Die DOCX und die Bilddatei(en) haben Sie bei Ihrem Thema bereits heruntergeladen. Bei Thema E halten Sie Ihre eigene Bilddatei bereit.',
                'Gehen Sie zum offenen OneDrive-Tab oder öffnen Sie <a href="https://www.microsoft365.com/" target="_blank" rel="noopener noreferrer">microsoft365.com</a> mit Ihrer Schulmail. Wählen Sie im App-Menü <b>OneDrive › Meine Dateien</b>.',
                'Öffnen Sie <b>Informatik › Textverarbeitung › Woche 49</b>. Fehlt ein Ordner, hilft die <a href="#ordner">Ordneranleitung</a>.',
            ], [2]),
            ('Laden Sie die Dateien hoch. Benennen Sie die DOCX <b>in OneDrive</b> um und öffnen Sie diese in der <b>Word-App</b>.', [
                'Im offenen Wochenordner wählen Sie <b>Neu hinzufügen › Dateien hochladen</b>. Sehen Sie oben <b>Hochladen</b>, wählen Sie dort <b>Dateien</b>.',
                'Öffnen Sie im Auswahlfenster <b>Downloads</b>. Klicken Sie die DOCX an. Halten Sie <kbd>ctrl</kbd> gedrückt und klicken Sie auch Ihre Bilddatei(en) an. Klicken Sie auf <b>Öffnen</b>. Liegt ein Bild woanders, laden Sie es in einem zweiten Durchgang hoch. Warten Sie, bis alle Dateien im Wochenordner sichtbar sind.',
                'Bei der DOCX in OneDrive: Zeigen Sie auf die Dateizeile. Klicken Sie auf <b>… › Umbenennen</b>. Geben Sie <b>Word_KW49_Nachname_Vorname</b> mit Ihrem Namen ein. Behalten Sie die bestehende Endung .docx und bestätigen Sie.',
                'Klicken Sie bei dieser umbenannten Datei auf <b>… › Öffnen › In App öffnen</b>. Bestätigen Sie gegebenenfalls <b>Microsoft Word öffnen</b>. Im eigenen Word-Fenster steht oben Ihr Dateiname. <b>Automatisches Speichern</b> soll eingeschaltet sein.',
            ], [1, 0, 4, 3]),
            ('Probieren Sie <kbd>ctrl + Z</kbd> aus. Damit nehmen Sie die letzte Änderung zurück.', [
                'Klicken Sie hinter ein Wort und tippen Sie ein <b>X</b>. Halten Sie <kbd>ctrl</kbd> gedrückt und tippen Sie einmal auf <kbd>Z</kbd>. Das X verschwindet.',
                'Das hilft auch bei einer Panne: Haben Sie einen Satz aus Versehen gelöscht, holt <kbd>ctrl + Z</kbd> ihn zurück. Bei mehreren Änderungen gehen Sie mit jedem Tastendruck einen Schritt zurück, vom jüngsten zum ältesten.',
                'Lassen Sie die Cloud-Datei für P2 geöffnet. Word speichert Ihre Änderungen in OneDrive automatisch, wenn der Schalter oben links eingeschaltet ist.',
            ], []),
        ],
        "tests": [
            ('Sehen Sie im OneDrive-Tab nach.', 'Ihre benannte DOCX und Ihre Bilddatei(en) stehen im Wochenordner.'),
            ('Vergleichen Sie mit dem Word-Fenster.', 'Oben steht Ihr eigener Dateiname. Automatisches Speichern ist ein. Das X ist verschwunden.'),
        ],
    },
    "P2": {
        "title": 'Wichtige Wörter hervorheben',
        "goal": 'Der Fliesstext steht in Aptos 11. Zwei wichtige Stellen fallen beim Überfliegen auf.',
        "actions": [
            ('Markieren Sie alles mit <kbd>ctrl + A</kbd>. Stellen Sie <b>Aptos</b> und <b>11</b> ein.', [
                'Ihre Startdatei steht in <b>Times New Roman, 13 Punkt</b>. Sie ändern jetzt die Schrift im ganzen Dokument.',
                'Klicken Sie zuerst in den Text und drücken Sie <kbd>ctrl + A</kbd>.',
                'Öffnen Sie <b>Start</b>. Wählen Sie im Schriftfeld <b>Aptos</b>. Geben Sie daneben <b>11</b> ein und bestätigen Sie mit <kbd>Enter</kbd>.',
                'Klicken Sie einmal in den Text. Jetzt ist die Markierung aufgehoben.',
            ], [0]),
            ('Markieren Sie zwei Schlüsselwörter nacheinander. Machen Sie jedes mit <b>F</b> fett.', [
                'Wählen Sie zwei Wörter oder kurze Wortgruppen, die eine wichtige Information tragen.',
                'Doppelklicken Sie auf das erste Wort. Klicken Sie unter <b>Start</b> auf <b>F</b>.',
                'Wiederholen Sie das beim zweiten Wort. Für eine Wortgruppe ziehen Sie die Maus vom ersten bis zum letzten Zeichen.',
            ], [1]),
            ('Probieren Sie Grösse, Kursivschrift, Unterstreichen und Farben an einer dritten Stelle aus. Nehmen Sie jeden Versuch zurück.', [
                'Markieren Sie ein anderes Wort. Stellen Sie probeweise <b>16</b> ein, dann wieder <b>11</b>.',
                'Testen Sie <b>K</b> für kursiv und <b>U</b> für unterstrichen. Ein zweiter Klick schaltet den jeweiligen Effekt aus.',
                'Testen Sie das <b>A mit Farblinie</b> und den <b>Textmarker</b>. Stellen Sie anschliessend die Schriftfarbe auf <b>Automatisch</b> und die Texthervorhebung auf <b>Keine Farbe</b>.',
            ], [2]),
        ],
        "tests": [
            ('Klicken Sie in ein normales Wort.', 'Unter «Start» stehen Aptos und 11.'),
            ('Überfliegen Sie Ihre Seite.', 'Genau Ihre zwei gewählten Stellen sind fett. Die Probeeffekte sind entfernt.'),
        ],
        "compare": [
            ('Alle Wörter haben dieselbe Stärke.', 'Ein Textabsatz ohne Hervorhebungen.'),
            ('Zwei wichtige Stellen sind fett.', 'Die gleichen Textstellen mit zwei fett hervorgehobenen Begriffen.'),
        ],
    },
    "P3": {
        "title": 'Absätze und Liste ordnen',
        "goal": 'Die Absätze sind gut getrennt. Zusammengehörende Einträge bilden eine echte Word-Liste.',
        "actions": [
            ('Markieren Sie alles. Wählen Sie <b>linksbündig</b>, <b>1,5 Zeilen</b>, <b>0 Pt. vor</b> und <b>6 Pt. nach</b>.', [
                'Klicken Sie in Ihren Word-Text. Mit <kbd>ctrl + A</kbd> markieren Sie alle Absätze.',
                'Öffnen Sie <b>Start › Absatz</b>. Ist «Absatz» ein grosser Knopf, klappen Sie ihn zuerst auf. Klicken Sie zum Öffnen des Dialogs auf den <b>kleinen schrägen Pfeil unten rechts</b>.',
                'Im Register <b>Einzüge und Abstände</b> wählen Sie <b>Ausrichtung: Links</b>. Unter <b>Abstand</b> tragen Sie <b>Vor: 0 Pt.</b> und <b>Nach: 6 Pt.</b> ein. Öffnen Sie die Liste <b>Zeilenabstand</b> und wählen Sie <b>1,5 Zeilen</b>.',
                'Entfernen Sie ein vorhandenes Häkchen bei <b>Keinen Abstand zwischen Absätzen gleicher Formatierung einfügen</b>. Klicken Sie auf <b>OK</b>.',
            ], [1, 0]),
            ('Markieren Sie die Zeilen aus dem Bild zu <b>Ihrem Thema</b>. Machen Sie daraus eine echte Word-Liste.', [
                'Klicken Sie einmal neben die bisherige Markierung. Suchen Sie im Dokument die erste farbig markierte Zeile aus dem Bild unten.',
                'Ziehen Sie vom Anfang des ersten Eintrags bis hinter das letzte Wort des letzten Eintrags. Der einleitende Satz und der folgende Absatz bleiben ausserhalb der Auswahl.',
                'Unter <b>Start › Absatz</b> klicken Sie auf die <b>Aufzählungszeichen</b> (Punkte mit Linien). Für eine feste Reihenfolge können Sie <b>Nummerierung</b> (1, 2, 3) wählen.',
            ], [2]),
            ('Blenden Sie <b>¶</b> ein. Entfernen Sie überzählige Leerabsätze und Leerzeichen. Blenden Sie <b>¶</b> wieder aus.', [
                'Klicken Sie unter <b>Start › Absatz</b> auf <b>¶</b>. Das Zeichen zeigt ein Absatzende. Kleine Punkte stehen für Leerzeichen.',
                'Löschen Sie leere Absätze, die bloss für Abstand sorgen. Lassen Sie die Absatzenden zwischen Textteilen und Listeneinträgen stehen.',
                'Klicken Sie erneut auf <b>¶</b>.',
            ], []),
        ],
        "tests": [
            ('Klicken Sie hinter den letzten Listeneintrag und drücken Sie Enter.', 'Word setzt selbst einen neuen Punkt oder eine neue Zahl. Nehmen Sie die Testzeile mit ctrl + Z zurück.'),
            ('Klicken Sie in einen normalen Absatz und öffnen Sie den Absatzdialog.', 'Links ausgerichtet, 1,5 Zeilen, vor 0 Pt. und nach 6 Pt.'),
        ],
        "compare": [
            ('Die Einträge stehen als einzelne Textzeilen da.', 'Listenabsätze ohne Aufzählungszeichen.'),
            ('Jeder Eintrag beginnt auf gleicher Höhe mit einem Listenzeichen.', 'Eingerückte Word-Liste mit vier automatisch gesetzten Punkten.'),
        ],
    },
    "P4": {
        "title": 'Titel und Überschriften zuweisen',
        "goal": 'Word erkennt den Titel und zwei gleichrangige Zwischenüberschriften.',
        "actions": [
            ('Klicken Sie in den Dokumenttitel. Wählen Sie die Formatvorlage <b>Titel</b>.', [
                'Klicken Sie auf ein Wort in der ersten Zeile Ihres Dokuments.',
                'Öffnen Sie <b>Start › Formatvorlagen</b>. Klicken Sie auf <b>Titel</b>. Die Vorlage gilt für den ganzen Absatz.',
            ], [0]),
            ('Klicken Sie in jede der beiden Zwischenüberschriften. Wählen Sie jeweils die Formatvorlage <b>Überschrift</b>.', [
                'Klicken Sie in die erste Zwischenüberschrift. Öffnen Sie <b>Start › Formatvorlagen</b> und wählen Sie die Kachel <b>Überschrift</b>. Sie ist in Ihrer Startdatei vorbereitet.',
                'Fehlt die Kachel auf den ersten Blick, öffnen Sie den Katalog über <b>Weitere</b> (Pfeil nach unten). Mit dem Mauszeiger über der Kachel sehen Sie den vollständigen Namen.',
                'Klicken Sie in die zweite Zwischenüberschrift und wählen Sie dieselbe Vorlage.',
            ], [0, 2, 1]),
        ],
        "tests": [
            ('Klicken Sie in den Titel und öffnen Sie die Formatvorlagen.', '«Titel» ist ausgewählt.'),
            ('Prüfen Sie beide Zwischenüberschriften auf dieselbe Weise.', 'Bei beiden ist die Vorlage «Überschrift» ausgewählt.'),
        ],
        "compare": [
            ('Titel und normaler Text sehen ähnlich aus.', 'Dokumentausschnitt ohne erkennbare Hierarchie.'),
            ('Titel und Zwischenüberschrift unterscheiden sich vom Fliesstext.', 'Der gleiche Ausschnitt mit formatiertem Titel und Zwischenüberschrift.'),
        ],
    },
    "P5": {
        "title": 'Ihr Bild einfügen und verkleinern',
        "goal": 'Ihr Foto ist unverzerrt, etwa 5–6 cm breit und trägt einen Bildnachweis.',
        "actions": [
            ('Klicken Sie unter der zweiten Zwischenüberschrift direkt vor das erste Wort des normalen Textes. Fügen Sie das Foto ein.', [
                'Setzen Sie den Cursor vor das erste Wort im Absatz direkt unter der zweiten Zwischenüberschrift.',
                'Wählen Sie <b>Einfügen › Bilder › Dieses Gerät</b>. Öffnen Sie <b>Downloads</b> und wählen Sie die Bilddatei, die Sie auf OneDrive hochgeladen haben. Für Thema E wählen Sie Ihr eigenes Bild an seinem Speicherort.',
                'Klicken Sie auf <b>Einfügen</b>. Ein Klick auf das Bild zeigt die Eckpunkte.',
            ], [2]),
            ('Ziehen Sie an einer <b>Ecke</b> des Bildes. Stellen Sie seine Breite auf etwa <b>5,5 cm</b> ein.', [
                'Klicken Sie auf das Bild. Ziehen Sie an einem Eckpunkt nach innen. So bleibt die Form erhalten.',
                'Unter <b>Bildformat › Grösse</b> können Sie die Breite ablesen oder eingeben. Lassen Sie das Seitenverhältnis gesperrt.',
            ], [0, 1]),
            ('Schreiben Sie unter den letzten Textabsatz, <b>von wem Ihr Foto stammt</b>. Den passenden Bildnachweis finden Sie gleich hier.', [
                'Vergleichen Sie Ihr Foto mit den kleinen Vorschaubildern bei diesem Schritt. Klicken Sie beim passenden Foto auf <b>Bildnachweis kopieren</b>. Bei einem selbst gemachten Foto genügt <b>Bild: eigene Aufnahme</b>.',
                'Klicken Sie in Ihren Word-Text und drücken Sie <kbd>ctrl + Ende</kbd>. Der Cursor steht am Ende des Dokuments. Drücken Sie einmal <kbd>Enter</kbd>. Falls ein Listenpunkt erscheint, beendet ein zweites <kbd>Enter</kbd> die Liste.',
                'Fügen Sie die kopierte Zeile mit <kbd>ctrl + V</kbd> ein. Sie steht als letzter eigener Absatz auf Ihrer Seite. Im Beispiel sehen Sie den letzten Satz und direkt darunter den Bildnachweis.',
            ], []),
        ],
        "tests": [
            ('Wählen Sie das Foto und schauen Sie unter «Bildformat › Grösse».', 'Die Breite liegt zwischen 5 und 6 cm. Das Motiv hat die gleiche Form wie im Original.'),
            ('Scrollen Sie zum Ende Ihrer Seite.', 'Dort steht der Nachweis für genau dieses Foto.'),
        ],
        "compare": [
            ('Das Bild gehört zum ersten Absatz unter der zweiten Zwischenüberschrift.', 'Textabsatz an der vorgesehenen Einfügestelle.'),
            ('Das eingefügte Foto steht zunächst in der Textzeile. Die Position gestalten Sie in P6.', 'Dokumentausschnitt mit proportional verkleinertem Bild im Text.'),
        ],
    },
    "P6": {
        "title": 'Zwei Bilder – zwei Textumbrüche',
        "goal": 'Im Übungsblatt bleiben zwei Bilder zum Vergleichen sichtbar. Auf Ihrem Infoblatt steht Ihr Foto rechts neben dem Text.',
        "actions": [
            ('Öffnen Sie das <b>Übungsblatt «Bildvergleich»</b> in Word. Kopieren Sie das Foto aus Ihrem Infoblatt einmal.', [
                'Laden Sie das Übungsblatt mit der Schaltfläche unten herunter. Laden Sie es wie in P1 in Ihren OneDrive-Ordner <b>Woche 49</b> hoch und wählen Sie dort <b>… › Öffnen › In App öffnen</b>.',
                'Sie haben jetzt zwei Word-Dokumente offen. Wechseln Sie zu <b>Word_KW49…</b>. Klicken Sie einmal auf Ihr verkleinertes Foto und drücken Sie <kbd>ctrl + C</kbd>. Wechseln Sie zurück zu <b>P6_Bildvergleich</b>.',
            ], []),
            ('Im Übungsblatt: Fügen Sie das Foto <b>zweimal</b> ein. Bild A erhält <b>Mit Text in Zeile</b>, Bild B erhält <b>Quadrat</b>.', [
                'Unter <b>Bild A</b> klicken Sie vor das Wort «Dieses». Drücken Sie <kbd>ctrl + V</kbd>. Wählen Sie am Bild <b>Layoutoptionen › Mit Text in Zeile</b>. Das Foto bleibt am Anfang der Textzeile.',
                'Unter <b>Bild B</b> klicken Sie ebenfalls vor «Dieses» und drücken <kbd>ctrl + V</kbd>. Klicken Sie auf dieses zweite Foto. Wählen Sie <b>Layoutoptionen › Quadrat</b> und <b>Mit Text verschieben</b>. Ziehen Sie nur Bild B nach rechts neben seinen Absatz.',
                'Vergleichen Sie A und B auf der Seite: Bei welchem Bild beginnen mehrere Zeilen links neben dem Foto? Prüfen Sie Ihre Beobachtung unten.',
            ], [0, 1]),
            ('Wechseln Sie zu <b>Word_KW49…</b>. Stellen Sie hier Ihr Foto auf <b>Quadrat</b> und <b>Mit Text verschieben</b>.', [
                'Im Infoblatt verwenden Sie das in P5 eingefügte Foto. Klicken Sie darauf. Öffnen Sie <b>Layoutoptionen</b> und wählen Sie <b>Quadrat</b> und <b>Mit Text verschieben</b>.',
                'Ziehen Sie es an den rechten Rand seines Absatzes unter der zweiten Zwischenüberschrift. Links neben dem Foto sollen mehrere Zeilen gut lesbar sein. Das Übungsblatt können Sie jetzt schliessen.',
            ], [2, 3]),
        ],
        "tests": [
            ('Vergleichen Sie beide Bilder im Übungsblatt.', 'A sitzt in einer Zeile. Bei B laufen mehrere Zeilen links am Foto vorbei.'),
            ('Prüfen Sie Ihr Infoblatt Word_KW49…', 'Es enthält Ihr Foto genau einmal. Bei diesem Foto sind «Quadrat» und «Mit Text verschieben» aktiv.'),
        ],
        "compare": [
            ('«Mit Text in Zeile» – das Foto nimmt einen Platz in einer Zeile ein.', 'Ein Foto steht wie ein sehr grosses Zeichen im Fliesstext.'),
            ('«Quadrat» – mehrere Textzeilen laufen links am Foto vorbei.', 'Gleiches Foto rechts im Absatz, Text fliesst an seiner linken Seite vorbei.'),
        ],
    },
    "P7": {
        "title": 'Ihre Datei für die Abgabe testen',
        "goal": 'Bild und Text bleiben zusammen, wenn sich das Dokument ändert. Ihre gespeicherte DOCX ist bereit für Teams.',
        "actions": [
            ('Fügen Sie vor der zweiten Zwischenüberschrift einen Absatz mit einem Testsatz ein. Beobachten Sie das Bild.', [
                'Klicken Sie direkt vor den ersten Buchstaben der zweiten Zwischenüberschrift und drücken Sie <kbd>Enter</kbd>.',
                'Klicken Sie in die leere Zeile darüber. Wählen Sie <b>Start › Formatvorlagen › Standard</b> und schreiben Sie einen passenden Satz.',
                'Überschrift, Text und Bild müssen zusammen nach unten rücken. Bleibt das Bild stehen? Prüfen Sie die Einstellung in <a href="#P6" data-step-link="P6">P6</a>.',
            ], [0]),
            ('Prüfen Sie die ganze A4-Seite und die Korrektursprache <b>Deutsch (Schweiz)</b>.', [
                'Lesen Sie Titel, zwei Zwischenüberschriften, Text und Liste. Prüfen Sie Bild und Nachweis. Entfernen Sie den Testsatz samt Absatz, falls Sie ihn für Ihren Text nicht brauchen.',
                'Markieren Sie mit <kbd>ctrl + A</kbd> den Text. Wählen Sie <b>Überprüfen › Sprache › Sprache für die Korrekturhilfen festlegen</b>.',
                'Wählen Sie <b>Deutsch (Schweiz)</b>. Prüfen Sie die markierten Wörter und berichtigen Sie tatsächliche Fehler.',
            ], [1, 2]),
            ('Warten Sie, bis Word <b>Gespeichert</b> anzeigt. Öffnen Sie Ihre Datei zur Kontrolle nochmals aus OneDrive.', [
                'Prüfen Sie oben im Word-Fenster, ob die letzte Änderung gespeichert ist. Bei «Wird gespeichert …» warten Sie. Bei einer Fehlermeldung prüfen Sie Verbindung und Schulkonto.',
                'Schliessen Sie die Datei. Öffnen Sie Ihre benannte DOCX in OneDrive unter <b>Informatik › Textverarbeitung › Woche 49</b> erneut über <b>… › Öffnen › In App öffnen</b>.',
                'Prüfen Sie den letzten Stand und wählen Sie unten <b>Zur Teams-Abgabe</b>.',
            ], [3]),
        ],
        "tests": [
            ('Prüfen Sie die wieder geöffnete Datei.', 'Ihr Bild steht bei seinem Absatz. Eine Seite enthält Text, Liste, Foto und Bildnachweis.'),
            ('Vergleichen Sie die Position des Bildes vor und nach Ihrem Testsatz.', 'Überschrift und Foto sind gemeinsam nach unten gerückt.'),
        ],
        "compare": [
            ('Merken Sie sich die Höhe der zweiten Überschrift und des Bildes.', 'Textabschnitt mit Foto vor dem Einfügen des Testsatzes.'),
            ('Ein neuer Absatz steht vor der Überschrift. Überschrift und Foto sind gemeinsam nach unten gerückt.', 'Der neue Absatz verschiebt den ganzen Abschnitt samt Bild nach unten.'),
        ],
    },
}

# The screen details are crops from the class's own Word installation.
SHOTS = {
    ("P1", 3): ("visual/word-schnellzugriff.png", "Originalansicht von Word mit Speichern und Rückgängig", "Der gebogene Pfeil nach links macht die letzte Änderung rückgängig."),
    ("P2", 1): ("media/word-schrift.png", "Word-Register Start, Gruppe Schriftart mit Schriftfeld und Grösse", "Das Grössenfeld steht rechts neben der Schriftart. Ändern Sie die angezeigte 12 auf 11."),

    ("P4", 1): ("visual/word-formatvorlagen.png", "Schaltfläche Formatvorlagen mit Pfeil darunter", "Mit «Formatvorlagen» öffnen Sie die Auswahl."),
    ("P5", 1): ("visual/word-einfuegen.png", "Word-Register Datei, Start und Einfügen", "Klicken Sie auf «Einfügen» und dann auf «Bilder»."),
}

BASE = "assets/week49/"
VIDEO_ACTION = {"P2": 2, "P3": 1, "P4": 2, "P6": 2}
MICRO_LINKS = {
    ("P5", 2): ("Eckpunkt im Microsoft-Bild ansehen", "https://support.microsoft.com/de-de/word/media/word-365-shape-sizing-handles.png"),
    ("P6", 2): ("Symbol «Layoutoptionen» im Microsoft-Bild ansehen", "https://support.microsoft.com/de-de/word/media/word-365-layout-options-button-on-image.png"),
}



def word_shot(shot):
    path, alt, caption = shot
    return f'''<figure class="wc49-shot"><a href="{BASE}{path}" target="_blank" rel="noopener"
        aria-label="{escape(alt)} – Originalaufnahme vergrössern"><img loading="lazy" src="{BASE}{path}"
        alt="{escape(alt)}"></a><figcaption>Word-Originalaufnahme · {escape(caption)}</figcaption></figure>'''


def comparison(step_id, card):
    if step_id == "P1":
        return f'''<aside class="wc49-model" aria-label="Beispiel für Ihre Arbeitskopie">
            <h4>So sieht Ihr Dateiname aus</h4>
            <div class="wc49-file"><span class="wc49-filetype">.docx</span>
            <b>Word_KW49_<wbr>Meier_<wbr>Lea.docx</b></div>
            <p class="wc49-caption">Ersetzen Sie «Meier» und «Lea» durch Ihren Nachnamen und Vornamen.</p>
            <p class="wc49-caption"><a href="#ordner">Ordneraufbau ansehen</a></p>
            </aside>'''
    if step_id in ("P3", "P5"):
        return ""
    if step_id == "P6":
        models = []
        for suffix, name, caption in (
            ("vorher", "Bild A · Mit Text in Zeile", "Das Bild besetzt einen Platz in einer Textzeile."),
            ("nachher", "Bild B · Quadrat", "Mehrere Textzeilen passen neben das Bild.")):
            url = f"{BASE}visual/p6-{suffix}.webp"
            models.append(f'<figure class="g49-shot"><a href="{url}" target="_blank" rel="noopener"><img src="{url}" alt="{escape(caption)}" loading="lazy"></a><figcaption><b>{name}</b><br>{caption}</figcaption></figure>')
        return '<aside class="g49-wrapmodel"><h4>Beide Ergebnisse im Vergleich</h4><div class="g49-gallery">' + "".join(models) + '</div></aside>'
    before_label, after_label = {
        "P6": ("In Zeile", "Quadrat"),
        "P7": ("Vor dem Test", "Mit Testsatz"),
    }.get(step_id, ("Vorher", "Ergebnis"))
    controls = []
    images = []
    for index, (suffix, label, checked) in enumerate((
        ("vorher", before_label, ""), ("nachher", after_label, " checked"),
    )):
        caption, alt = card["compare"][index]
        option = f"{step_id}-{suffix}"
        path = f"{BASE}visual/{step_id.lower()}-{suffix}.webp"
        controls.append(f'<input class="wc49-radio" type="radio" name="{step_id}-bild" id="{option}" value="{suffix}"{checked}><label for="{option}">{label}</label>')
        images.append(f'''<figure class="wc49-figure wc49-{suffix}"><a href="{path}" target="_blank"
            rel="noopener" aria-label="{escape(alt)} – Bild vergrössern"><img src="{path}" loading="lazy" alt="{escape(alt)}"></a>
            <figcaption>{escape(caption)} <a href="{path}" target="_blank" rel="noopener">Bild vergrössern</a></figcaption></figure>''')
    return f'''<fieldset class="wc49-model wc49-compare">
        <legend>Dokumentbeispiel · Smartphonefotos</legend>
        {''.join(controls)}
        {''.join(images)}
        </fieldset>'''


def microsoft_picture(url, label):
    return f'''<div class="original49"><button class="button49 light" type="button" aria-expanded="false"
        data-original-src="{url}" data-original-alt="{escape(label)}">{escape(label)}</button>
        <div data-original-slot></div><a class="original-source49" href="{url}" target="_blank" rel="noopener noreferrer">Quelle: Microsoft</a></div>'''


def action(step, number, data, video, guides):
    title, guide, help_indexes = data
    step_id = step["id"]
    shot = SHOTS.get((step_id, number))
    extra = word_shot(shot) if shot else ""
    if (step_id, number) in MICRO_LINKS:
        label, url = MICRO_LINKS[step_id, number]
        extra += microsoft_picture(url, label)
    problems = []
    for index in help_indexes:
        entry = step["help"][index]
        # The redesigned P7 has three actions rather than the previous six.
        content = entry["html"].replace("wie in Schritt 4 beschrieben", "wie im Klickweg zur Korrektursprache beschrieben")
        problems.append(f'<details class="wc49-trouble"><summary>{escape(entry["title"])}</summary><div>{content}</div></details>')
    if VIDEO_ACTION.get(step_id) == number and step.get("video"):
        problems.append(f'<details class="wc49-trouble"><summary>Video · {escape(step["video"]["label"])}</summary><div>{video(step["video"])}</div></details>')
    moves = "".join(f"<li>{item}</li>" for item in guide)
    return f'''<li class="wc49-action"><details data-guide49>
        <summary><span class="wc49-count" aria-hidden="true">{number}</span><span>{title}</span>
        <span class="wc49-toggle" aria-hidden="true"></span></summary>
        <div class="wc49-actioninner"><ol class="wc49-moves">{moves}</ol>{extra}{''.join(problems)}</div></details>{guides.get((step_id, number), '')}</li>'''


def step_navigation(step_id):
    number = int(step_id[1:])
    if number == 1:
        back = '<a class="button49 quiet" href="#thema">Zum Material</a>'
    else:
        back = f'<a class="button49 quiet" href="#P{number-1}" data-step-link="P{number-1}">Zurück zu P{number-1}</a>'
    if number < 7:
        forward = f'<a class="button49" href="#P{number+1}" data-step-link="P{number+1}">Weiter mit P{number+1}</a>'
    else:
        forward = '<a class="button49" href="#abgabe">Zur Teams-Abgabe</a>'
    return '<nav class="step-controls49" aria-label="Weiter im Lernweg">' + back + forward + '</nav>'


def render_step(step, video, guides):
    """Render a single native-HTML lesson. The site manages navigation and stored checks."""
    step_id = step["id"]
    card = CARDS[step_id]
    actions = "".join(action(step, number, item, video, guides) for number, item in enumerate(card["actions"], 1))
    tests = "".join(f'<li><strong>{escape(test)}</strong> {escape(result)}</li>' for test, result in card["tests"])
    return f'''<section class="step49 wc49" id="{step_id}" data-step="{step_id}" aria-labelledby="{step_id}-title">
        <div class="step-top49"><p class="eyebrow49">Pflichtschritt {step_id[1:]} von 7</p><span>{escape(step["time"])}</span></div>
        <h3 tabindex="-1" id="{step_id}-title">{escape(card["title"])}</h3>
        <p class="wc49-goal"><b>Ihr Ziel</b> {escape(card["goal"])}</p>
        <div class="wc49-lesson"><div class="wc49-tasklist">
        <h4>Ihr Auftrag</h4>
        <p class="wc49-hint">Für den Klickweg und Hilfen öffnen Sie die jeweilige Zeile.</p>
        <ol class="wc49-actions">{actions}</ol></div>
        {comparison(step_id, card)}</div>
        <div class="check49 wc49-test"><h4>Selbstkontrolle in Word</h4>
        <ul>{tests}</ul><label><input type="checkbox" data-check="{step_id}"><span>Ich habe mein Ergebnis geprüft.</span></label></div>
        {step_navigation(step_id)}</section>'''
