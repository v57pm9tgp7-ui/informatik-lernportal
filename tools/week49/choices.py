"""Topic materials and optional practice for the Word workshop."""
from html import escape
from pathlib import PurePosixPath

from downloads import download_url

ASSETS = "assets/week49/"
TITLE = {
    "A": "Smartphonefotos",
    "B": "Ein Tag in Bern",
    "C": "Gemüse-Wraps",
    "D": "Zeichnen lernen",
    "E": "Mein eigenes Thema",
}
PHOTO_TITLE = {
    "smartphone-fotografieren": "Fotografieren mit dem Handy",
    "smartphone-park": "Blick durch die Kamera",
    "bern-aare": "An der Aare",
    "bern-altstadt": "Die Berner Altstadt",
    "gemuese-wrap": "Gemüse-Wrap mit Hummus",
    "wraps": "Wrap im Querschnitt",
    "zeichnen-bleistifte": "Eine Reihe Zeichenstifte",
    "zeichnen-farbstifte": "Fünf Farbstifte",
}


def help_at(title, content):
    return f'<details class="cx-help"><summary>{title}</summary><div>{content}</div></details>'


def outside(url, label):
    return f'<a href="{escape(url, quote=True)}" target="_blank" rel="noopener noreferrer">{label}</a>'


def image_tag(photo, css_class):
    return (f'<img class="{css_class}" src="{escape(photo["file"])}" alt="{escape(photo["alt"])}" '
            f'width="{photo["width"]}" height="{photo["height"]}" loading="lazy">')


def photo_download(photo):
    source = outside(photo["sourceUrl"], "Wikimedia Commons")
    licence = outside(photo["licenseUrl"], escape(photo["license"]))
    credit = f'Bild: {escape(photo["author"])} · {source} · {licence}.'
    help_text = ('<p>Markieren und kopieren Sie die folgende Zeile. Fügen Sie sie in P5 unten in Ihr Word-Dokument ein.</p>'
                 f'<p class="cx-credit" data-photo-credit="{photo["id"]}">{credit}</p>'
                 '<p>Falls Sie das Foto zuschneiden, ergänzen Sie «Ausschnitt verändert».</p>')
    name = PHOTO_TITLE[photo["id"]]
    return f'''<article class="cx-photo-download">
      {image_tag(photo, "cx-photo")}
      <div class="cx-photo-copy"><h5>{name}</h5>
        <a class="cx-download" href="{download_url(photo["file"])}" download="{escape(PurePosixPath(photo["file"]).name)}" aria-label="{name} herunterladen (JPG)">Bild herunterladen</a>
        {help_at("Bildnachweis für P5", help_text)}
      </div></article>'''


def topic_button(topic, photos):
    code = topic["id"]
    if photos:
        illustration = image_tag(photos[0], "cx-cover")
        blurb = ""
    else:
        illustration = '<span class="cx-own-thumb" aria-hidden="true"><span></span></span>'
        blurb = '<p>Ihr Text und Ihr Bild liegen bereits bereit.</p>'
    return f'''<article class="cx-topic {'cx-own' if not photos else ''}" data-theme-card="{code}">
      {illustration}<div class="cx-topic-text">
      <h3><span class="cx-letter">{code}</span>{TITLE[code]}</h3>{blurb}
      <button class="cx-select" type="button" data-choose-theme="{code}" aria-controls="selected-materials"
        aria-label="{TITLE[code]} als Thema wählen" aria-pressed="false">Thema wählen</button></div></article>'''


def replacement_text(topic):
    text = ''.join(f'<p>{escape(paragraph)}</p>' for _, paragraph in topic["blocks"])
    return help_at("Die Startdatei lädt nicht", f'''<p>Versuchen Sie zuerst «Link speichern unter …» beim Download. Als Ersatz öffnen Sie in Ihrer Word-App ein leeres Dokument und speichern es in Ihrem Schul-OneDrive im <a href="#ordner">Wochenordner</a>.
      Kopieren Sie den Titel und den Text aus diesem Feld. Wählen Sie beim Einfügen «Nur den Text übernehmen». Die Hilfe in P4 zeigt, wie Sie die Vorlage «Überschrift» bei Bedarf ergänzen.</p>
      <div class="cx-raw"><p>{escape(topic["title"])}</p>{text}</div>''')


def topic_material(topic, photos):
    code = topic["id"]
    if photos:
        start_help = replacement_text(topic)
        images = ''.join(photo_download(photo) for photo in photos)
        picture_part = f'''<div class="cx-picture-material"><h4><span>2</span> Bild auswählen und herunterladen</h4>
            <div class="cx-photo-options">{images}</div></div>'''
        ready = 'Haben Sie die DOCX und Ihre Bilddatei(en) heruntergeladen? In P1 laden Sie diese in OneDrive im Browser hoch.'
    else:
        start_help = help_at("Was gehört in meinen Text?", '<p>Schreiben Sie etwa 180–220 Wörter. Setzen Sie einen Haupttitel und zwei Zwischenüberschriften. Planen Sie eine Liste mit mehreren Punkten ein.</p>')
        picture_part = '''<div class="cx-picture-material"><h4><span>2</span> Eigenes Bild bereitlegen</h4>
        <p>Verwenden Sie ein eigenes oder freigegebenes Bild. Halten Sie die Bilddatei bereit. In P1 laden Sie sie zusammen mit Ihrer DOCX in den Wochenordner hoch.</p>
        <details class="cx-help"><summary>Welche Quelle brauche ich für P5?</summary><div><p>Bei einem selbst gemachten Foto genügt «Bild: eigene Aufnahme». Bei einem fremden Foto brauchen Sie den Namen der Person, die Quelle und die Lizenz.</p></div></details></div>'''
        ready = 'Haben Sie die Vorlage, Ihren Text und die Bilddatei? Falls etwas fehlt, wählen Sie oben eines der vorbereiteten Themen.'
    browser_help = help_at('Eine Vorschau öffnet sich. Was jetzt?', '<p>Schliessen Sie die Vorschau und prüfen Sie mit <kbd>ctrl + J</kbd> die Downloads. Fehlt die DOCX, klicken Sie mit der rechten Maustaste auf «Startdatei herunterladen». Wählen Sie <b>Link speichern unter …</b> bzw. <b>Verknüpfung speichern unter …</b>. Behalten Sie die Endung <b>.docx</b>.</p>')
    doc_note = "Die Datei enthält den vorbereiteten Text." if photos else "Ersetzen Sie die Hinweise in der Vorlage durch Ihren Text."
    return f'''<div class="cx-material" data-theme-material="{code}">
      <h3 class="cx-material-title">{escape(topic["title"])}</h3><div class="cx-kit">
      <div class="cx-doc-material"><h4><span>1</span> Word-Datei laden</h4>
        <p>{doc_note}</p><a class="cx-file" href="{download_url(topic["filename"])}" download="{escape(topic["filename"])}">
          <span class="cx-file-type" aria-hidden="true">W</span><span>Startdatei herunterladen<small>Word · .docx</small></span></a>
          <p><b>In Word für Windows bearbeiten.</b> Die Klickwege und Bildoptionen dieser Werkstatt beziehen sich auf die Desktop-App. In P1 laden Sie die DOCX zuerst in OneDrive im Browser hoch und öffnen diese Cloud-Datei in der Word-App.</p>
          {browser_help}{start_help}</div>{picture_part}</div>
      <div class="cx-ready"><p><b>Alles bereit?</b> {ready}</p>
        <a class="button49" href="#P1" data-step-link="P1">Mit P1 beginnen</a></div></div>'''


def render_topics(topics, media):
    by_topic = {t["id"]: [p for p in media["photos"] if p["topic"] == t["id"]] for t in topics}
    by_topic["C"].sort(key=lambda p: p["id"] != "gemuese-wrap")
    cards = ''.join(topic_button(t, by_topic[t["id"]]) for t in topics)
    materials = ''.join(topic_material(t, by_topic[t["id"]]) for t in topics)
    return f'''<section id="thema" class="section49 cx">
      <header class="section-head49"><div><h2>Wählen Sie Ihr Thema</h2>
      <p>Zu jedem Foto gibt es einen vorbereiteten Text. Wählen Sie ein Thema, um die Dateien zu sehen.</p></div></header>
      <div class="cx-catalog">{cards}</div>
      <div id="selected-materials" class="cx-materials"><p class="eyebrow49" id="selected-heading" tabindex="-1">Ihr Material</p>{materials}</div>
      </section>'''


# Each goal describes a visible outcome. The shorter task doubles as a
# challenge prompt. Open help stays immediately beside the relevant action.
TASKS = {
    "W1": ("Text passend einfügen", "Ein kopierter Satz sieht aus wie Ihr übriger Text.",
           "Vergleichen Sie den Satz mit dem normalen Absatz. Hat er dieselbe Schrift und ist der gelbe Hintergrund verschwunden?"),
    "W2": ("Format übertragen", "Zwei Begriffe erhalten dieselbe Hervorhebung.",
           "Klicken Sie nacheinander in beide Wörter. Zeigt Word dieselbe Schriftgrösse und bei beiden die Schaltfläche «Fett» als aktiv?"),
    "W3": ("Ein Bild zuschneiden", "Ein störender Rand verschwindet, das Motiv bleibt ganz.",
           "Ist der gewählte Rand verschwunden? Sehen Sie das ganze Hauptmotiv und bleiben alle Textzeilen lesbar?"),
    "W4": ("Drei Umbrüche vergleichen", "Sie können zeigen, wann Text neben dem Bild steht.",
           "Schalten Sie zwischen «Oben und unten» und «Quadrat» um. Bei «Quadrat» stehen Zeilen neben dem Bild, bei «Oben und unten» bleibt dort Platz frei."),
    "W5": ("Vier Fehler finden", "Eine zweite Word-Datei ist wieder sauber formatiert.",
           "Klicken Sie in den Titel und prüfen Sie die Vorlage «Titel». Drücken Sie am Listenende Enter. Erscheint ein neuer Punkt? Nehmen Sie den Test mit ctrl + Z zurück."),
    "W6": ("PDF erstellen und prüfen", "Im selben Ordner liegen Ihr Word-Dokument und die fertige PDF.",
           "Öffnen Sie die PDF. Zeigt sie genau eine Seite mit vollständigem Bild? Öffnen Sie den Ordner und suchen Sie auch die .docx-Datei."),
}


def task_actions(task):
    code = task["id"]
    def helper(index):
        h = task["help"][index]
        return help_at(escape(h["title"]), h["html"])

    if code == "W1":
        snippet = task["snippet"]
        return [
            f'''Kopieren Sie diesen <b>farbigen Satz</b> mit <kbd>ctrl + C</kbd>.<div class="cx-snippet">{snippet}</div>''',
            'Erstellen Sie in Word einen neuen Absatz hinter einem normalen Textabsatz. Wählen Sie unter <b>Start</b> den Pfeil bei <b>Einfügen</b> und dann <b>Nur den Text übernehmen</b>.' + helper(0) + helper(1),
            'Prüfen Sie das Ergebnis. Entfernen Sie anschliessend den Testsatz samt Zusatzabsatz und speichern Sie.',
        ]
    if code == "W2":
        shot = ('<figure class="cx-toolshot"><img loading="lazy" width="146" height="151" '
                'src="assets/week49/media/word-zwischenablage.png" alt="Word-Register Start: kleiner Pinsel unten rechts in der Gruppe Zwischenablage.">'
                '<figcaption>Originalansicht · der kleine Pinsel unten rechts</figcaption></figure>')
        return [
            'Markieren Sie in Word ein <b>fettes Wort</b> mitsamt seinen Buchstaben.',
            'Klicken Sie unter <b>Start</b> auf den Pinsel <b>Format übertragen</b>. Streichen Sie mit dem Mauszeiger über den zweiten Begriff.' +
            help_at("Wo ist der Pinsel?", shot) + helper(1),
            'Vergleichen Sie die Wörter. Passt die zweite Hervorhebung, speichern Sie. Sonst nehmen Sie sie nach dem Test mit <kbd>ctrl + Z</kbd> zurück.' + helper(0),
        ]
    if code == "W3":
        return [
            'Wählen Sie an Ihrem Foto einen Rand, an dem etwas Unwichtiges zu sehen ist.',
            'Klicken Sie auf Ihr Bild. Wählen Sie <b>Bildformat</b> und <b>Zuschneiden</b>. Ziehen Sie eine <b>schwarze Markierung</b> am Rand nach innen.' + helper(0),
            'Klicken Sie neben das Bild. Prüfen Sie den Ausschnitt. Ergänzen Sie beim Bildnachweis «Ausschnitt verändert» und speichern Sie.' + helper(1),
        ]
    if code == "W4":
        return [
            'Speichern Sie. Klicken Sie auf das Bild und öffnen Sie <b>Bildformat</b>, dann <b>Textumbruch</b>.' + helper(0),
            'Probieren Sie nacheinander <b>Mit Text in Zeile</b>, <b>Quadrat</b> und <b>Oben und unten</b>. Beobachten Sie jedes Mal die Zeilen links oder rechts vom Bild.',
            'Wählen Sie für Ihre Seite wieder <b>Quadrat</b> und <b>Mit Text verschieben</b>. Platzieren Sie das Bild rechts bei seinem Absatz und speichern Sie.' + helper(1),
        ]
    if code == "W5":
        hints = help_at("Die vier Stellen einzeln finden", '<ol>' + ''.join(f'<li>{value}</li>' for value in task["steps"][1:5]) + '</ol>')
        return [
            'Speichern Sie Ihre Arbeit. Laden Sie die separate Fehlerdatei herunter. Öffnen Sie sie im Datei-Explorer mit Rechtsklick und <b>Öffnen mit › Word</b>.' + f'<a class="cx-file" href="{download_url(task["download"])}" download="{escape(PurePosixPath(task["download"]).name)}"><span class="cx-file-type" aria-hidden="true">W</span><span>Fehlerdatei laden<small>Word · .docx</small></span></a>',
            'Suchen Sie vier Abweichungen. Prüfen Sie <b>Titelvorlage, Ausrichtung, Schriftgrösse und Liste</b>. Korrigieren Sie die Stellen.' + hints + helper(1),
            'Prüfen Sie beide Textabsätze (linksbündig, Aptos 11) und die vier Listeneinträge. Speichern Sie als <b>W5_Repariert_Nachname.docx</b> im OneDrive-Ordner <b>Woche 49</b>.',
        ]
    return [
        'Speichern Sie Ihr Word-Dokument. Öffnen Sie <b>Datei</b>, <b>Exportieren</b> und <b>PDF/XPS-Dokument erstellen</b>.' + helper(0),
        'Klicken Sie auf <b>PDF/XPS erstellen</b>. Wählen Sie <b>Schul-OneDrive › Informatik › Textverarbeitung › Woche 49</b> und den Dateityp <b>PDF</b>. Speichern Sie mit <b>Veröffentlichen</b> unter <b>Word_KW49_Nachname_Vorname.pdf</b>.' + helper(1),
        'Öffnen Sie die PDF im Wochenordner und prüfen Sie sie. Falls die PDF in Downloads liegt, laden Sie sie wie in P1 im Browser in Ihren Wochenordner hoch. Ihre PDF bleibt als Zusatzübung im Wochenordner.',
    ]


def task_preview(code):
    if code == "W3":
        url = ASSETS + 'media/smartphone-park.jpg'
        return f'''<figure class="cx-example"><div class="cx-crop-compare">
         <div><span><img src="{url}" alt="Beispielfoto einer Hand mit Smartphone im Park." loading="lazy"></span><b>Ganzes Bild</b></div>
         <div class="cx-cropped"><span><img src="{url}" alt="Ausschnitt desselben Fotos. Der engere Bildrand betont das Smartphone." loading="lazy"></span><b>Engerer Ausschnitt</b></div></div>
         <figcaption>Beispiel · Lubo Minar, CC0 · zweites Bild zugeschnitten</figcaption></figure>'''
    if code == "W4":
        examples = []
        for path, caption, alt in (
            ("p6-vorher", "Mit Text in Zeile", "Das Bild steht im Absatz wie ein grosses Zeichen."),
            ("p6-nachher", "Quadrat", "Neben dem rechts platzierten Bild stehen mehrere Textzeilen."),
        ):
            url = f"{ASSETS}visual/{path}.webp"
            examples.append(f'<figure><a href="{url}" target="_blank" rel="noopener" aria-label="Dokumentbeispiel {caption} vergrössern"><img src="{url}" width="1075" height="641" alt="{alt}" loading="lazy"></a><figcaption>{caption}</figcaption></figure>')
        return '<div class="cx-wrap-compare">' + ''.join(examples) + '</div>'
    if code == "W5":
        url = ASSETS + 'visual/w5-fehler.webp'
        return f'''<figure class="cx-repair"><a href="{url}" target="_blank" rel="noopener" aria-label="Ausschnitt der Fehlerdatei vergrössern">
        <img loading="lazy" src="{url}" alt="Vor dem Auslösen: ein auffällig grosser Absatz und vier Zeilen mit getippten Bindestrichen." width="1315" height="478"></a>
        <figcaption>Zwei der vier Fehler finden Sie in diesem Abschnitt.</figcaption></figure>'''
    if code == "W6":
        return '''<figure class="cx-example"><div class="cx-format-pair">
          <div><b>.docx</b><span>Hier bearbeiten Sie Ihren Text.</span></div>
          <div><b>.pdf</b><span>Hier prüfen Sie die fertige Seite.</span></div></div></figure>'''
    return ""


def task_card(task):
    code = task["id"]
    title, goal, check = TASKS[code]
    actions = ''.join(f'<li>{action}</li>' for action in task_actions(task))
    source = ('<p class="cx-doclink">' + outside(task["source"], "Microsoft-Hilfe zu dieser Funktion") + '</p>') if task.get("source") else ""
    return f'''<details class="cx-task" id="{code}" name="cx-optional49">
      <summary><span class="cx-code">{code}</span><span class="cx-task-description">
      <span class="cx-task-title">{title}</span><span class="cx-time">{escape(task["time"])}</span></span>
      <span class="cx-chevron" aria-hidden="true"></span></summary>
      <div class="cx-task-body"><p class="small49">Freiwillig nach der Teams-Abgabe.</p><p class="cx-goal"><b>Ihr Ergebnis</b>{goal}</p>
        {('<p class="cx-doclink">Öffnen Sie Ihre DOCX und wählen Sie <b>Datei › Speichern unter</b> oder <b>Kopie speichern</b>. Geben Sie der Kopie im Wochenordner einen neuen Namen. Arbeiten Sie hier in dieser Kopie weiter.</p>' if code in ("W1", "W2", "W3", "W4") else "")}
        {task_preview(code)}<ol class="cx-steps">{actions}</ol>
        <div class="cx-test"><h4>Am Ergebnis prüfen</h4><p>{check}</p>
        <label><input type="checkbox" data-check="{code}"> <span>Ausprobiert und selbst geprüft</span></label></div>
        {source}
      </div></details>'''


def render_optional(optional):
    cards = {w["id"]: task_card(w) for w in optional}
    groups = []
    for name, codes in (("Am Text", ("W1", "W2")), ("Am Bild", ("W3", "W4")), ("Am Dokument", ("W5", "W6"))):
        groups.append(f'<div class="cx-group"><h3>{name}</h3>{"".join(cards[c] for c in codes)}</div>')
    return f'''<section id="wahl" class="section49 cx">
      <header class="section-head49"><div><h2>Eine Funktion vertiefen</h2>
      <p>Teams zeigt «Abgegeben»? Dann ist Ihr Pflichtteil abgeschlossen. Wenn noch Zeit bleibt, wählen Sie eine Aufgabe. Öffnen Sie die Karte, bearbeiten Sie den Auftrag und haken Sie am Ende die Selbstkontrolle ab. Eine weitere Abgabe ist dafür nicht nötig.</p></div></header>
      <div class="cx-groups">{"".join(groups)}</div>
      <a class="button49" href="#auftraege">Meinen Arbeitsstand ansehen</a></section>'''
