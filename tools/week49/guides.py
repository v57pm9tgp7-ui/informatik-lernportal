"""Visual instructions next to the action they support."""
from html import escape
from choices import TITLE, PHOTO_TITLE, image_tag, outside
from downloads import download_url

BASE = "assets/week49/anleitung/"
OWN_LIST = ["Erster Punkt Ihrer Liste", "Zweiter Punkt Ihrer Liste", "Dritter Punkt Ihrer Liste", "Vierter Punkt Ihrer Liste"]
LIST_NAMES = {"A":"Die vier Fototipps", "B":"Die vier Dinge für den Ausflug", "C":"Die fünf Zutatenzeilen", "D":"Die vier Schritte der Zeichenübung", "E":"Die vier Listeneinträge Ihrer Vorlage"}


def figure(stem, alt, caption, compact=False):
    path = BASE + stem + ".webp"
    size = " small" if compact else ""
    return f'<figure class="g49-shot{size}"><a href="{path}" target="_blank" rel="noopener" aria-label="{escape(alt)} · vergrössern"><img src="{path}" loading="lazy" alt="{escape(alt)}"></a><figcaption>{caption}</figcaption></figure>'


def theme_picker(label):
    options = ''.join(f'<option value="{k}">{k} · {v}</option>' for k,v in TITLE.items())
    return f'<label class="g49-picker">{label}<select data-guide-theme><option value="">Thema auswählen …</option>{options}</select></label>'


def list_guide(topics):
    panels = []
    for topic in topics:
        code = topic["id"]
        entries = [s for kind,s in topic.get("blocks",[]) if kind=="list"] if code!="E" else OWN_LIST
        alt = LIST_NAMES[code] + ". " + " ".join(entries)
        support = "Markieren Sie alle farbig hinterlegten Einträge in Ihrer Word-Datei."
        if code!="E":
            index = next(i for i,(kind,_) in enumerate(topic["blocks"]) if kind=="list")
            heading = next(value for kind,value in reversed(topic["blocks"][:index]) if kind=="heading")
            support = f'Suchen Sie im Dokument den Abschnitt <b>«{escape(heading)}»</b>. Markieren Sie dort die farbig gezeigten Einträge.'
        if code=="E":
            support = "Haben Sie die Platzhalter schon ersetzt? Markieren Sie an dieser Stelle Ihre eigenen Listenpunkte."
        pic = figure("liste-"+code.lower(),alt,"Ausschnitt aus Ihrer Word-Vorlage nach der Schrift- und Absatzformatierung. Die Markierung zeigt die Auswahl.")
        panels.append(f'<div data-guide-for="{code}"><h5>{LIST_NAMES[code]}</h5><p>{support}</p>{pic}<details class="g49-read"><summary>Die Zeilen als Text lesen</summary><ul>{"".join("<li>"+escape(e)+"</li>" for e in entries)}</ul></details></div>')
    return '<div class="g49-focus">'+theme_picker("Listenbild für Ihr Thema")+'<p data-guide-empty>Wählen Sie Ihr Thema. Das Bild zeigt Ihnen dann genau die richtigen Listenzeilen.</p>'+''.join(panels)+figure("word-liste","Start, Gruppe Absatz. Links Punkte mit Linien, rechts Zahlen mit Linien.","Links <b>Aufzählungszeichen</b>, daneben <b>Nummerierung</b>.",True)+'</div>'


def photo_credits(topics, photos):
    panels=[]
    for topic in topics:
        code=topic["id"]
        tiles=[]
        for pic in photos:
            if pic["topic"]!=code:
                continue
            ident=pic["id"]
            source=outside(pic["sourceUrl"],"Wikimedia Commons")
            licence=outside(pic["licenseUrl"],escape(pic["license"]))
            txt=f'Bild: {escape(pic["author"])} · {source} · {licence}.'
            tiles.append(f'''<article class="g49-credit"><div class="g49-credit-head">{image_tag(pic,"g49-thumb")}<b>{PHOTO_TITLE[ident]}</b></div>
            <p id="nachweis-{ident}">{txt}</p><button type="button" class="button49 light" data-copy-credit="nachweis-{ident}">Bildnachweis kopieren</button>
            <span role="status" class="g49-copy-status"></span></article>''')
        if code=="E":
            tiles.append('''<article class="g49-credit"><b>Ihr selbst gemachtes Foto</b><p id="nachweis-eigen">Bild: eigene Aufnahme</p><button type="button" class="button49 light" data-copy-credit="nachweis-eigen">Bildnachweis kopieren</button><span role="status" class="g49-copy-status"></span></article><article class="g49-credit"><b>Ein erlaubtes Foto einer anderen Person</b><p>Tragen Sie den Namen, den Link zur Bildquelle und die Lizenz ein. Bei persönlicher Erlaubnis schreiben Sie beispielsweise «Bild: [Name], mit Erlaubnis verwendet».</p></article>''')
        example = code.lower() if code!="E" else "a"
        caption = "So endet eine fertige Seite: letzter Textabsatz, darunter in einer eigenen Zeile der Bildnachweis. Der grüne Hintergrund markiert nur das Beispiel."
        if code=="E":
            caption = "Beispiel aus dem Thema Smartphonefotos. Auf Ihrer Seite steht an dieser Stelle der Nachweis für Ihr eigenes Bild."
        panels.append(f'<div data-guide-for="{code}"><h5>Welches Foto haben Sie eingefügt?</h5><div class="g49-credits">{"".join(tiles)}</div>{figure("nachweis-"+example,"Unter dem letzten Satz des fertigen Dokuments steht eine eigene Zeile mit Bildquelle und Lizenz.",caption)}</div>')
    return '<div class="g49-focus">'+theme_picker("Bildnachweise für Ihr Thema")+'<p data-guide-empty>Wählen Sie Ihr Thema. Hier erscheinen die Fotos mit ihren kopierbaren Nachweisen.</p>'+''.join(panels)+'</div>'


def action_guides(topics, media):
    return {
        ("P1",2): '<div class="g49-gallery">'+figure("onedrive-upload-neu","OneDrive im Browser mit Add new und Files upload","<b>1 · Hochladen.</b> «Neu hinzufügen › Dateien hochladen» (im Bild auf Englisch).",True)+figure("onedrive-umbenennen","Originalaufnahme des OneDrive-Dateimenüs mit markiertem Befehl Umbenennen","<b>2 · Umbenennen.</b> In der Zeile Ihrer DOCX zuerst auf die drei Punkte klicken.",True)+figure("onedrive-app","OneDrive-Untermenü mit markiertem Befehl In App öffnen","<b>3 · In App öffnen.</b> Wählen Sie bei der umbenannten Datei «Öffnen › In App öffnen».",True)+'</div><details class="g49-read"><summary>Bei mir steht oben «Hochladen».</summary>'+figure("onedrive-upload","OneDrive im Browser, Hochladen-Menü mit Dateien und Ordner","In dieser deutschen Ansicht wählen Sie <b>Hochladen › Dateien</b>.",True)+'</details>',
        ("P3",1): '<div class="g49-focus"><div class="g49-dialog">'+figure("word-dialogpfeil","Word-Menüband: Der kleine diagonale Pfeil in der rechten unteren Ecke von Absatz ist umrahmt.","<b>1 · Dialog öffnen.</b> Start › Absatz. Der markierte Pfeil sitzt ganz unten rechts.",True)+figure("word-absatzwerte","Word-Dialog Einzüge und Abstände: Links, vor 0 Pt., nach 6 Pt. und Zeilenabstand 1,5 Zeilen.","<b>2 · Werte einstellen.</b> Die grünen Felder zeigen Ihre Zielwerte. Danach unten im Dialog auf <b>OK</b> klicken.")+'</div></div>',
        ("P3",2): list_guide(topics),
        ("P5",3): photo_credits(topics,media["photos"]),
        ("P6",1): f'<a class="cx-file g49-lab" href="{download_url("P6_Bildvergleich.docx")}" download="P6_Bildvergleich.docx"><span class="cx-file-type" aria-hidden="true">W</span><span>Übungsblatt «Bildvergleich» herunterladen<small>Word · Nur zum Üben · Die Datei für Teams heisst Word_KW49…</small></span></a>',
        ("P6",2): '<div class="g49-focus">'+figure("word-textumbruch","Word-Layoutoptionen mit drei Markierungen: Einzelbild oben, links unter Mit Textumbruch und Mit Text verschieben.","<b>Bild A:</b> Einzelsymbol oben. <b>Bild B:</b> Erstes Symbol links unter «Mit Textumbruch», danach «Mit Text verschieben».", True)+'<details class="g49-read"><summary>Selbstkontrolle: Bei welchem Bild stehen mehrere Zeilen links?</summary><p><b>Bei Bild B.</b> Bei A sitzt das Foto wie ein grosser Buchstabe in einer einzigen Zeile. Bei B lässt der rechteckige Textumbruch mehrere Zeilen neben dem Foto zu.</p></details></div>',
    }


def render_submission():
    attach=figure("teams-anhaengen","Der Bereich Meine Arbeit unten in der Aufgabe mit der Büroklammer und Arbeit hinzufügen.","Unten in der geöffneten Aufgabe: <b>Meine Arbeit › Anfügen</b>. In dieser Ansicht heisst es «Arbeit hinzufügen».",True)
    cloud=figure("teams-clouddateien","Das Wolkensymbol mit dem Menüeintrag Cloud files, der auf Deutsch Clouddateien heisst.","Wählen Sie <b>Clouddateien</b>. Der englische Bildausschnitt zeigt denselben Eintrag «Cloud files» mit dem Wolkensymbol.",True)
    drive=figure("teams-onedrive","Dateiauswahl in Teams mit dem Eintrag OneDrive.","Im Dateifenster wählen Sie Ihr <b>OneDrive</b> und öffnen Ihren Wochenordner.",True)
    turnin=figure("teams-abgeben","Die Teams-Schaltfläche Abgeben.","Nach dem Anfügen klicken Sie auf <b>Abgeben</b>.",True)
    return f'''<div class="submission49"><p class="eyebrow49">Aufgabe in Ihrer Klasse</p><h3 data-gs1d-text="GS1D · Infoblatt in Teams abgeben">Woche 49 · Word: Text und Bild gestalten</h3>
        <ol class="submit-steps49">
        <li><b>In Teams zur Aufgabe gehen</b><span><span data-gs1d-text="Öffnen Sie in Teams die Klasse GS1D. Wählen Sie unter «Aufgaben» den Auftrag zum Word-Infoblatt.">Öffnen Sie Ihre Klasse, dann <strong>Aufgaben</strong> und die Aufgabe mit dem Titel oben.</span> Scrollen Sie unter den Auftrag zu <strong>Meine Arbeit</strong>. Klicken Sie bei der Büroklammer auf <strong>Anfügen</strong> oder <strong>Arbeit hinzufügen</strong>.</span>{attach}</li>
        <li><b>«Clouddateien» wählen</b><span>Klicken Sie im Menü auf die <strong>Wolke</strong>. Öffnen Sie Ihr Schul-OneDrive und unter «Meine Dateien» den Ordner <strong>Informatik › Textverarbeitung › Woche 49</strong>.</span><div class="g49-gallery">{cloud}{drive}</div></li>
        <li><b>Die eigene fertige DOCX anfügen</b><span>Markieren Sie <strong>Word_KW49_<wbr>Nachname_<wbr>Vorname.docx</strong> mit Ihrem Namen und klicken Sie auf <strong>Anfügen</strong> oder <strong>Öffnen</strong>. Prüfen Sie unter «Meine Arbeit», ob der richtige Dateiname angezeigt wird. Das P6-Übungsblatt bleibt in OneDrive.</span></li>
        <li><b>Abgeben und Bestätigung prüfen</b><span>Klicken Sie in der Aufgabe auf <strong>Abgeben</strong>. Warten Sie, bis Teams <strong>Abgegeben</strong> oder eine Abgabezeit anzeigt.</span>{turnin}</li></ol>
        <details class="g49-read"><summary>Die Datei fehlt in der Auswahl.</summary><p>Öffnen Sie «Meine Dateien» in Ihrem Schul-OneDrive. Prüfen Sie Ordner, Schulkonto und Dateinamen. Warten Sie in Word auf «Gespeichert». Kehren Sie zur Aufgabe zurück und öffnen Sie «Anfügen › Clouddateien» erneut.</p></details>
        <label><input type="checkbox" data-check="teams-confirmed"> Ich habe die Abgabebestätigung in Teams gesehen.</label>
        <p class="small49">Dieses Häkchen hält Ihren Arbeitsstand auf dieser Webseite fest.</p>
        <aside class="g49-next"><h4 data-next-label>Teams zeigt «Abgegeben»?</h4><p>Ihr Pflichtteil ist fertig. Haben Sie noch Zeit? Wählen Sie <b>eine</b> Aufgabe nach Interesse. Die Wahlaufgabe prüfen Sie selbst. Sie müssen sie nicht erneut in Teams abgeben.</p>
        <a class="button49" href="#wahl">W1–W6 ansehen und eine Aufgabe wählen</a>
        <p class="g49-small">Text: W1/W2 · Bild: W3/W4 · Dokument: W5/W6</p></aside></div>'''
