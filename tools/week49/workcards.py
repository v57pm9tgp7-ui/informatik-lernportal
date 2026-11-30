"""Guided work cards for the desktop Word workshop. Built into the static page."""

from html import escape


# Each numbered action is complete enough to follow with the guides closed.
# Help indexes point to the matching, existing troubleshooting entries in steps.json.
CARDS = {
    "P1": {
        "title": "Ihre Arbeitsdatei in Word öffnen",
        "goal": "Ihre DOCX und Ihr Bild liegen im Wochenordner Ihres Schul-OneDrive. Sie arbeiten in der Word-App für Windows.",
        "actions": [
            ("Kopieren Sie die heruntergeladene DOCX und Ihr Bild in den Ordner <b>Woche 49</b>.",
             ["Falls etwas fehlt, öffnen Sie die <a href=\"#ordner\">Ordneranleitung</a> oder laden Sie das <a href=\"#selected-materials\">Material zu Ihrem Thema</a> herunter.",
              "Öffnen Sie im Windows-Datei-Explorer <b>Downloads</b>. Klicken Sie auf die Startdatei. Halten Sie <kbd>ctrl</kbd> gedrückt und klicken Sie auf das gewählte Bild. Kopieren Sie beide mit <kbd>ctrl + C</kbd>. Liegt Ihr eigenes Bild in einem anderen Ordner, kopieren Sie es einzeln.",
              "Öffnen Sie <b>Schul-OneDrive › Informatik › Textverarbeitung › Woche 49</b>. Drücken Sie <kbd>ctrl + V</kbd>. Haben Sie die Dateien schon direkt dort gespeichert, gehen Sie weiter."],
             [1, 2]),
            ("Geben Sie der DOCX Ihren Namen. Öffnen Sie sie aus <b>Woche 49</b> mit <b>Word</b>.",
             ["Klicken Sie die Word-Datei im Wochenordner einmal an. Drücken Sie <kbd>F2</kbd> für Umbenennen.",
              "Ersetzen Sie den markierten Namen durch <b>Word_KW49_Nachname_Vorname</b> und setzen Sie Ihren eigenen Nachnamen und Vornamen ein. Lassen Sie die bestehende Endung unverändert. Drücken Sie <kbd>Enter</kbd>.",
              "Klicken Sie mit der rechten Maustaste auf die Datei und wählen Sie <b>Öffnen mit › Word</b>. Word öffnet ein eigenes Fenster mit dem Dateinamen oben. Falls diese Übungsdatei in der geschützten Ansicht startet, wählen Sie <b>Bearbeitung aktivieren</b>."],
             [0, 3]),
            ("Tippen Sie ein X. Machen Sie es mit <kbd>ctrl + Z</kbd> rückgängig und speichern Sie mit <kbd>ctrl + S</kbd>.",
             ["Klicken Sie hinter ein Wort im Text und tippen Sie <b>X</b>.",
              "Halten Sie <kbd>ctrl</kbd> gedrückt und drücken Sie kurz <kbd>Z</kbd>. Lassen Sie die Tasten los. Das X verschwindet.",
              "Speichern Sie und lassen Sie die Datei für P2 geöffnet."], []),
        ],
        "tests": [
            ("Öffnen Sie «Woche 49» in Ihrem Schul-OneDrive.", "Ihre benannte DOCX und Ihr Bild liegen darin."),
            ("Sehen Sie an der Teststelle im Word-Fenster nach.", "Das X ist wieder weg. Oben im Word-Fenster steht Ihr eigener Dateiname."),
        ],
    },
    "P2": {
        "title": "Wichtige Wörter hervorheben",
        "goal": "Der Fliesstext steht in Aptos 11. Zwei wichtige Stellen fallen beim Überfliegen auf.",
        "actions": [
            ("Markieren Sie alles mit <kbd>ctrl + A</kbd>. Stellen Sie <b>Aptos</b> und <b>11</b> ein.",
             ["Klicken Sie zuerst in den Text und drücken Sie <kbd>ctrl + A</kbd>.",
              "Öffnen Sie <b>Start</b>. Wählen Sie im Schriftfeld <b>Aptos</b>. Geben Sie daneben <b>11</b> ein und bestätigen Sie mit <kbd>Enter</kbd>.",
              "Klicken Sie einmal in den Text. Jetzt ist die Markierung aufgehoben."], [0]),
            ("Markieren Sie zwei Schlüsselwörter nacheinander. Machen Sie jedes mit <b>F</b> fett.",
             ["Wählen Sie zwei Wörter oder kurze Wortgruppen, die eine wichtige Information tragen.",
              "Doppelklicken Sie auf das erste Wort. Klicken Sie unter <b>Start</b> auf <b>F</b>.",
              "Wiederholen Sie das beim zweiten Wort. Für eine Wortgruppe ziehen Sie die Maus vom ersten bis zum letzten Zeichen."], [1]),
            ("Probieren Sie Grösse, Kursivschrift, Unterstreichen und Farben an einer dritten Stelle aus. Nehmen Sie jeden Versuch zurück.",
             ["Markieren Sie ein anderes Wort. Stellen Sie probeweise <b>16</b> ein, dann wieder <b>11</b>.",
              "Testen Sie <b>K</b> für kursiv und <b>U</b> für unterstrichen. Ein zweiter Klick schaltet den jeweiligen Effekt aus.",
              "Testen Sie das <b>A mit Farblinie</b> und den <b>Textmarker</b>. Stellen Sie anschliessend die Schriftfarbe auf <b>Automatisch</b> und die Texthervorhebung auf <b>Keine Farbe</b>."], [2]),
        ],
        "tests": [
            ("Klicken Sie in ein normales Wort.", "Unter «Start» stehen Aptos und 11."),
            ("Überfliegen Sie Ihre Seite.", "Genau Ihre zwei gewählten Stellen sind fett. Die Probeeffekte sind entfernt."),
        ],
        "compare": (
            ("Alle Wörter haben dieselbe Stärke.", "Ein Textabsatz ohne Hervorhebungen."),
            ("Zwei wichtige Stellen sind fett.", "Die gleichen Textstellen mit zwei fett hervorgehobenen Begriffen."),
        ),
    },
    "P3": {
        "title": "Absätze und Liste ordnen",
        "goal": "Die Absätze sind gut getrennt. Zusammengehörende Einträge bilden eine echte Word-Liste.",
        "actions": [
            ("Markieren Sie alles. Wählen Sie <b>linksbündig</b>, <b>1,5 Zeilen</b>, <b>0 Pt. vor</b> und <b>6 Pt. nach</b>.",
             ["Klicken Sie in den Text und drücken Sie <kbd>ctrl + A</kbd>.",
              "Unter <b>Start › Absatz</b> klicken Sie auf <b>Linksbündig</b>. Öffnen Sie den kleinen Dialogpfeil unten rechts in der Gruppe.",
              "Unter <b>Einzüge und Abstände</b> stellen Sie den Zeilenabstand auf <b>1,5 Zeilen</b> und den Abstand auf <b>vor 0 Pt.</b> und <b>nach 6 Pt.</b>.",
              "Entfernen Sie, falls gesetzt, das Häkchen bei <b>Keinen Abstand zwischen Absätzen gleicher Formatierung einfügen</b>. Bestätigen Sie mit <b>OK</b>."], [1, 0]),
            ("Markieren Sie nur die Listenzeilen. Klicken Sie auf <b>Aufzählungszeichen</b> oder <b>Nummerierung</b>.",
             ["Klicken Sie einmal in den Text, damit die bisherige Markierung verschwindet.",
              "Markieren Sie vom ersten bis zum letzten Listeneintrag. Lassen Sie die Überschrift und den nächsten Absatz ausserhalb der Markierung.",
              "Unter <b>Start › Absatz</b> wählen Sie Punkte für eine Sammlung oder Zahlen für eine Reihenfolge."], [2]),
            ("Blenden Sie <b>¶</b> ein. Entfernen Sie überzählige Leerabsätze und Leerzeichen. Blenden Sie <b>¶</b> wieder aus.",
             ["Klicken Sie unter <b>Start › Absatz</b> auf <b>¶</b>. Das Zeichen zeigt ein Absatzende. Kleine Punkte stehen für Leerzeichen.",
              "Löschen Sie leere Absätze, die bloss für Abstand sorgen. Lassen Sie die Absatzenden zwischen Textteilen und Listeneinträgen stehen.",
              "Klicken Sie erneut auf <b>¶</b>."], []),
        ],
        "tests": [
            ("Klicken Sie hinter den letzten Listeneintrag und drücken Sie Enter.", "Word setzt selbst einen neuen Punkt oder eine neue Zahl. Nehmen Sie die Testzeile mit ctrl + Z zurück."),
            ("Klicken Sie in einen normalen Absatz und öffnen Sie den Absatzdialog.", "Links ausgerichtet, 1,5 Zeilen, vor 0 Pt. und nach 6 Pt."),
        ],
        "compare": (
            ("Die Einträge stehen als einzelne Textzeilen da.", "Listenabsätze ohne Aufzählungszeichen."),
            ("Jeder Eintrag beginnt auf gleicher Höhe mit einem Listenzeichen.", "Eingerückte Word-Liste mit vier automatisch gesetzten Punkten."),
        ),
    },
    "P4": {
        "title": "Titel und Überschriften zuweisen",
        "goal": "Word erkennt den Titel und zwei gleichrangige Zwischenüberschriften.",
        "actions": [
            ("Klicken Sie in den Dokumenttitel. Wählen Sie die Formatvorlage <b>Titel</b>.",
             ["Klicken Sie auf ein Wort in der ersten Zeile Ihres Dokuments.",
              "Öffnen Sie <b>Start › Formatvorlagen</b>. Klicken Sie auf <b>Titel</b>. Die Vorlage gilt für den ganzen Absatz."], [0]),
            ("Klicken Sie nacheinander in beide Zwischenüberschriften. Wählen Sie jedes Mal <b>Überschrift 1</b>.",
             ["Klicken Sie in die erste Zwischenüberschrift und unter <b>Start › Formatvorlagen</b> auf <b>Überschrift 1</b>.",
              "Klicken Sie in die zweite Zwischenüberschrift und wählen Sie nochmals dieselbe Vorlage."], [2, 1]),
        ],
        "tests": [
            ("Klicken Sie in den Titel und öffnen Sie die Formatvorlagen.", "«Titel» ist ausgewählt."),
            ("Prüfen Sie beide Zwischenüberschriften auf dieselbe Weise.", "Bei beiden ist «Überschrift 1» ausgewählt."),
        ],
        "compare": (
            ("Titel und normaler Text sehen ähnlich aus.", "Dokumentausschnitt ohne erkennbare Hierarchie."),
            ("Titel und Zwischenüberschrift unterscheiden sich vom Fliesstext.", "Der gleiche Ausschnitt mit formatiertem Titel und Zwischenüberschrift."),
        ),
    },
    "P5": {
        "title": "Ihr Bild einfügen und verkleinern",
        "goal": "Ihr Foto ist unverzerrt, etwa 5–6 cm breit und trägt einen Bildnachweis.",
        "actions": [
            ("Klicken Sie unter der zweiten Zwischenüberschrift direkt vor das erste Wort des normalen Textes. Fügen Sie das Foto ein.",
             ["Falls Ihr Foto noch fehlt, laden Sie bei <a href=\"#thema\">Ihrem Thema</a> ein Bild herunter. Für Thema E verwenden Sie Ihr vorhandenes Bild.",
              "Setzen Sie den Cursor an die Einfügestelle. Wählen Sie <b>Einfügen › Bilder › Dieses Gerät</b>.",
              "Öffnen Sie im Schul-OneDrive <b>Informatik › Textverarbeitung › Woche 49</b>, wählen Sie das Bild und klicken Sie auf <b>Einfügen</b>. Bei der Ablage über OneDrive online wählen Sie Ihre lokale Bilddatei aus Downloads."], [2]),
            ("Ziehen Sie an einer <b>Ecke</b> des Bildes. Stellen Sie seine Breite auf etwa <b>5,5 cm</b> ein.",
             ["Klicken Sie auf das Bild. Ziehen Sie an einem Eckpunkt nach innen. So bleibt die Form erhalten.",
              "Unter <b>Bildformat › Grösse</b> können Sie die Breite ablesen oder eingeben. Lassen Sie das Seitenverhältnis gesperrt."], [0, 1]),
            ("Setzen Sie den Bildnachweis ans Ende Ihres Dokuments.",
             ["Kopieren Sie den Nachweis mit den Links von der Bildkarte bei <a href=\"#thema\">Ihrem Thema</a> und fügen Sie ihn am Dokumentende ein.",
              "Für ein eigenes Foto schreiben Sie <b>Bild: eigene Aufnahme</b>. Bei einem anderen freigegebenen Foto nennen Sie Urheber, Quelle und Lizenz."], []),
        ],
        "tests": [
            ("Wählen Sie das Foto und schauen Sie unter «Bildformat › Grösse».", "Die Breite liegt zwischen 5 und 6 cm. Das Motiv hat die gleiche Form wie im Original."),
            ("Scrollen Sie zum Ende Ihrer Seite.", "Dort steht der Nachweis für genau dieses Foto."),
        ],
        "compare": (
            ("Das Bild gehört zum ersten Absatz unter der zweiten Zwischenüberschrift.", "Textabsatz an der vorgesehenen Einfügestelle."),
            ("Das eingefügte Foto steht zunächst in der Textzeile. Die Position gestalten Sie in P6.", "Dokumentausschnitt mit proportional verkleinertem Bild im Text."),
        ),
    },
    "P6": {
        "title": "Text am Bild vorbeifliessen lassen",
        "goal": "Das Bild steht rechts neben dem passenden Absatz. Links davon bleibt der Text gut lesbar.",
        "actions": [
            ("Wählen Sie das Bild. Vergleichen Sie in <b>Layoutoptionen</b> zuerst <b>Mit Text in Zeile</b> und dann <b>Quadrat</b>.",
             ["Klicken Sie einmal auf das Bild. Neben dem Bild erscheint das Symbol <b>Layoutoptionen</b>.",
              "Klicken Sie darauf und wählen Sie <b>Mit Text in Zeile</b>. Das Bild verhält sich wie ein grosses Zeichen im Text.",
              "Öffnen Sie die Layoutoptionen erneut. Wählen Sie unter <b>Mit Textumbruch</b> die Option <b>Quadrat</b>."], [0]),
            ("Wählen Sie <b>Mit Text verschieben</b>. Ziehen Sie das Foto rechts neben seinen Absatz.",
             ["Öffnen Sie die Layoutoptionen am Bild und aktivieren Sie <b>Mit Text verschieben</b>.",
              "Ziehen Sie das Bild seitwärts an den rechten Rand des Textbereichs. Es bleibt unter der zweiten Zwischenüberschrift.",
              "Lassen Sie etwas Platz zwischen Text und Bild. Lesen Sie die Zeilen links neben dem Bild."], [1, 2, 3]),
        ],
        "tests": [
            ("Lesen Sie die Zeilen neben dem Foto.", "Alle Wörter sind sichtbar und lassen sich ohne Unterbrechung lesen."),
            ("Öffnen Sie die Layoutoptionen erneut.", "«Quadrat» und «Mit Text verschieben» sind aktiv. Speichern Sie mit ctrl + S."),
        ],
        "compare": (
            ("«Mit Text in Zeile» – das Foto nimmt einen Platz in einer Zeile ein.", "Ein Foto steht wie ein sehr grosses Zeichen im Fliesstext."),
            ("«Quadrat» – mehrere Textzeilen laufen links am Foto vorbei.", "Gleiches Foto rechts im Absatz, Text fliesst an seiner linken Seite vorbei."),
        ),
    },
    "P7": {
        "title": "Ihre Datei für die Abgabe testen",
        "goal": "Bild und Text bleiben zusammen, wenn sich das Dokument ändert. Ihre gespeicherte DOCX ist bereit für Teams.",
        "actions": [
            ("Fügen Sie vor der zweiten Zwischenüberschrift einen Absatz mit einem Testsatz ein. Beobachten Sie das Bild.",
             ["Klicken Sie direkt vor den ersten Buchstaben der zweiten Zwischenüberschrift und drücken Sie <kbd>Enter</kbd>.",
              "Klicken Sie in die leere Zeile darüber. Wählen Sie <b>Start › Formatvorlagen › Standard</b> und schreiben Sie einen passenden Satz.",
              "Überschrift, Text und Bild müssen zusammen nach unten rücken. Bleibt das Bild stehen? Prüfen Sie die Einstellung in <a href=\"#P6\" data-step-link=\"P6\">P6</a>."], [0]),
            ("Prüfen Sie die ganze A4-Seite und die Korrektursprache <b>Deutsch (Schweiz)</b>.",
             ["Lesen Sie Titel, zwei Zwischenüberschriften, Text und Liste. Prüfen Sie Bild und Nachweis. Entfernen Sie den Testsatz samt Absatz, falls Sie ihn für Ihren Text nicht brauchen.",
              "Markieren Sie mit <kbd>ctrl + A</kbd> den Text. Wählen Sie <b>Überprüfen › Sprache › Sprache für die Korrekturhilfen festlegen</b>.",
              "Wählen Sie <b>Deutsch (Schweiz)</b>. Prüfen Sie die markierten Wörter und berichtigen Sie tatsächliche Fehler."], [1, 2]),
            ("Speichern und schliessen Sie die Datei. Öffnen Sie sie nochmals aus dem Ordner <b>Woche 49</b> in Ihrem Schul-OneDrive.",
             ["Drücken Sie <kbd>ctrl + S</kbd>. Schliessen Sie die Datei und öffnen Sie sie wieder aus dem Ordner <b>Woche 49</b> in Ihrem Schul-OneDrive.",
              "Arbeiten Sie mit der lokalen Ersatzkopie? Laden Sie die zuletzt gespeicherte DOCX in Ihren OneDrive-Wochenordner hoch, ersetzen Sie dort Ihre eigene ältere Version und prüfen Sie die Änderungszeit. Öffnen Sie Ihre Datei immer in der Desktop-App.",
              "Nach der Selbstkontrolle wählen Sie unten <b>Zur Teams-Abgabe</b>."], [3]),
        ],
        "tests": [
            ("Prüfen Sie die wieder geöffnete Datei.", "Ihr Bild steht bei seinem Absatz. Eine Seite enthält Text, Liste, Foto und Bildnachweis."),
            ("Vergleichen Sie die Position des Bildes vor und nach Ihrem Testsatz.", "Überschrift und Foto sind gemeinsam nach unten gerückt."),
        ],
        "compare": (
            ("Merken Sie sich die Höhe der zweiten Überschrift und des Bildes.", "Textabschnitt mit Foto vor dem Einfügen des Testsatzes."),
            ("Ein neuer Absatz steht vor der Überschrift. Überschrift und Foto sind gemeinsam nach unten gerückt.", "Der neue Absatz verschiebt den ganzen Abschnitt samt Bild nach unten."),
        ),
    },
}

# The screen details are crops from the class's own Word installation.
SHOTS = {
    ("P1", 3): ("visual/word-schnellzugriff.png", "Originalansicht von Word mit Speichern und Rückgängig", "Auch oben im Fenster finden Sie Speichern und Rückgängig."),
    ("P2", 1): ("media/word-schrift.png", "Word-Register Start, Gruppe Schriftart mit Schriftfeld und Grösse", "Das Grössenfeld steht rechts neben der Schriftart. Ändern Sie die angezeigte 12 auf 11."),
    ("P3", 1): ("visual/word-absatz.png", "Schaltfläche Absatz mit Pfeil darunter", "Klicken Sie auf «Absatz», um die Werkzeuge aufzuklappen."),
    ("P4", 1): ("visual/word-formatvorlagen.png", "Schaltfläche Formatvorlagen mit Pfeil darunter", "Mit «Formatvorlagen» öffnen Sie die Auswahl."),
    ("P5", 1): ("visual/word-einfuegen.png", "Word-Register Datei, Start und Einfügen", "Klicken Sie auf «Einfügen» und dann auf «Bilder»."),
}

BASE = "assets/week49/"
VIDEO_ACTION = {"P2": 2, "P3": 1, "P4": 2, "P6": 1}
MICRO_LINKS = {
    ("P5", 2): ("Eckpunkt im Microsoft-Bild ansehen", "https://support.microsoft.com/de-de/word/media/word-365-shape-sizing-handles.png"),
    ("P6", 1): ("Symbol «Layoutoptionen» im Microsoft-Bild ansehen", "https://support.microsoft.com/de-de/word/media/word-365-layout-options-button-on-image.png"),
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


def action(step, number, data, video):
    title, guide, help_indexes = data
    step_id = step["id"]
    shot = SHOTS.get((step_id, number))
    extra = word_shot(shot) if shot else ""
    if (step_id, number) in MICRO_LINKS:
        label, url = MICRO_LINKS[step_id, number]
        extra += microsoft_picture(url, label)
    if step_id == "P6" and number == 1:
        extra += '''<details class="wc49-trouble"><summary>Welches der Symbole ist «Quadrat»?</summary><div>
            <p>Unter «Mit Textumbruch» ist «Quadrat» oben links. Im Microsoft-Beispiel ist «Eng» hervorgehoben. Wählen Sie das Symbol links daneben.</p>
            ''' + microsoft_picture("https://support.microsoft.com/de-de/word/media/o15-wd-layout-options-box.png", "Word-Menü von Microsoft einblenden") + '</div></details>'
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
        <div class="wc49-actioninner"><ol class="wc49-moves">{moves}</ol>{extra}{''.join(problems)}</div></details></li>'''


def step_navigation(step_id):
    number = int(step_id[1:])
    if number == 1:
        back = '<a class="button49 quiet" href="#thema">Zum Material</a>'
    else:
        back = f'<a class="button49 quiet" href="#P{number-1}" data-step-link="P{number-1}">Zurück zu P{number-1}</a>'
    if number < 6:
        forward = f'<a class="button49" href="#P{number+1}" data-step-link="P{number+1}">Weiter mit P{number+1}</a>'
    elif number == 6:
        forward = '<a class="button49 light" href="#wahl">Eine Wahlaufgabe machen</a><a class="button49" href="#P7" data-step-link="P7">Weiter mit P7</a>'
    else:
        forward = '<a class="button49" href="#abgabe">Zur Teams-Abgabe</a>'
    return '<nav class="step-controls49" aria-label="Weiter im Lernweg">' + back + forward + '</nav>'


def render_step(step, video):
    """Render a single native-HTML lesson. The site manages navigation and stored checks."""
    step_id = step["id"]
    card = CARDS[step_id]
    actions = "".join(action(step, number, item, video) for number, item in enumerate(card["actions"], 1))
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
