#!/usr/bin/env python3
"""Build the reproducible Word files for MediaInfoLab week 49.

Run with the Codex bundled Python. The deliberately plain starter files leave
heading/list formatting to learners. The finished example has real OOXML image
wrapping; its PNG is a rendering of a document, never a recreated Word UI.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls
from docx.shared import Cm, Pt, RGBColor
from docx.opc.constants import RELATIONSHIP_TYPE as RT

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "dist/assets/week49/materials"

TOPICS = [
    {
        "id": "A", "title": "Bessere Smartphonefotos", "shortTitle": "Smartphonefotos",
        "filename": "A_Smartphonefotos_Start.docx",
        "description": "Ein übersichtliches Informationsblatt für Menschen, die mit dem Smartphone bewusster fotografieren möchten.",
        "blocks": [
            ["body", "Ein gutes Foto beginnt mit einer Entscheidung: Was soll die betrachtende Person zuerst sehen? Ein Gegenstand, ein Gesicht oder eine besondere Stimmung kann im Mittelpunkt stehen. Mit dem Smartphone können Sie verschiedene Möglichkeiten direkt ausprobieren. Dafür brauchen Sie weder eine neue Kamera noch aufwendige Filter. Oft verbessert bereits ein kleiner Wechsel des Standorts das Bild."],
            ["heading", "Licht und Bildausschnitt"],
            ["body", "Fotografieren Sie einen Gegenstand einmal am Fenster und einmal weiter im Raum. Vergleichen Sie die Schatten und Farben. Weiches Licht von der Seite lässt Formen häufig gut erkennen. Achten Sie auch auf den Hintergrund: Unruhige Muster oder angeschnittene Gegenstände können vom eigentlichen Motiv ablenken."],
            ["body", "Gehen Sie näher heran oder verändern Sie Ihre Höhe. Eine Aufnahme auf Augenhöhe wirkt anders als ein Blick von oben. Machen Sie mehrere Varianten und vergleichen Sie diese in Ruhe."],
            ["heading", "Vor dem Auslösen"],
            ["body", "Nehmen Sie sich für die Vorbereitung einen kurzen Moment. Prüfen Sie die folgenden Punkte, bevor Sie das Bild aufnehmen."],
            ["list", "Reinigen Sie die Kameralinse mit einem weichen Tuch."],
            ["list", "Wählen Sie ein deutlich erkennbares Hauptmotiv."],
            ["list", "Prüfen Sie den Hintergrund und die Bildränder."],
            ["list", "Halten Sie das Smartphone beim Auslösen ruhig."],
            ["body", "Wählen Sie anschliessend das überzeugendste Foto aus. Überlegen Sie, welche Entscheidung den Unterschied gemacht hat. So entdecken Sie nach und nach Ihre eigenen Vorlieben."],
        ],
    },
    {
        "id": "B", "title": "Einen Tagesausflug planen", "shortTitle": "Tagesausflug",
        "filename": "B_Tagesausflug_Start.docx",
        "description": "Ein Informationsblatt, mit dem sich ein Tagesausflug ohne überladenes Programm vorbereiten lässt.",
        "blocks": [
            ["body", "Ein gelungener Tagesausflug braucht kein dichtes Programm. Entscheiden Sie zuerst, was Ihnen wichtig ist: draussen sein, etwas Neues entdecken oder gemeinsam Zeit verbringen. Ein Hauptziel und eine zusätzliche Möglichkeit reichen oft aus. So bleibt Platz für Pausen und spontane Entscheidungen. Diese Hinweise helfen Ihnen, einen Ausflug vorzubereiten, der zu Ihrer Gruppe passt."],
            ["heading", "Ein passendes Programm"],
            ["body", "Für einen Tag in Bern könnten Sie beispielsweise einen Spaziergang mit einem Museumsbesuch verbinden. Wählen Sie Orte, die sich ohne lange Umwege erreichen lassen. Prüfen Sie vor der Abfahrt die aktuellen Öffnungszeiten, Eintrittspreise und Verbindungen. Planen Sie auch ein, wie viel Zeit die Wege zwischen den einzelnen Orten benötigen."],
            ["body", "Vereinbaren Sie einen klaren Treffpunkt und eine ungefähre Rückkehrzeit. Besprechen Sie, welche Ausgaben entstehen und ob Sie etwas zu essen mitnehmen. Für schlechtes Wetter ist eine einfache Alternative hilfreich."],
            ["heading", "Das kommt mit"],
            ["body", "Passen Sie Ihre Ausrüstung an die Jahreszeit und das geplante Programm an. Diese kurze Liste können Sie bei Bedarf ergänzen."],
            ["list", "Eine gefüllte Trinkflasche und eine kleine Verpflegung"],
            ["list", "Zum Wetter passende Kleidung und bequeme Schuhe"],
            ["list", "Ein geladenes Smartphone und die benötigten Tickets"],
            ["list", "Die wichtigsten Angaben zu Treffpunkt und Rückreise"],
            ["body", "Kontrollieren Sie am Vorabend Wetter und Verbindungen nochmals. Kleine Anpassungen sind meistens einfacher, solange Sie noch zu Hause sind."],
        ],
    },
    {
        "id": "C", "title": "Gemüse-Wraps mit Hummus zubereiten", "shortTitle": "Ein einfaches Gericht",
        "filename": "C_Gericht_Start.docx",
        "description": "Eine übersichtliche Rezeptseite für einfache Wraps mit frischem Gemüse und Hummus.",
        "blocks": [
            ["body", "Wraps mit Gemüse und Hummus eignen sich als einfache Mahlzeit und lassen sich nach Geschmack verändern. Sie brauchen dafür keinen Herd. Für zwei Portionen benötigen Sie nur wenige Zutaten. Bereiten Sie zuerst alles auf der Arbeitsfläche vor. Dann müssen Sie während der Zubereitung nicht nach einzelnen Zutaten oder Geräten suchen."],
            ["heading", "Zutaten für zwei Portionen"],
            ["body", "Verwenden Sie diese Mengen als Ausgangspunkt. Wählen Sie Gemüse, das Sie gerne mögen, und passen Sie die Würzung Ihrem Geschmack an."],
            ["list", "Zwei grosse oder vier kleine Tortillas"],
            ["list", "Etwa 150 Gramm Hummus aus Kichererbsen"],
            ["list", "Eine halbe Gurke, eine Peperoni und eine Karotte"],
            ["list", "Einige Salatblätter und etwas Zitronensaft"],
            ["list", "Salz, Pfeffer und nach Wunsch frische Kräuter"],
            ["heading", "So bereiten Sie das Gericht zu"],
            ["body", "Waschen Sie Gemüse und Salat. Schneiden Sie Gurke und Peperoni in dünne Streifen. Raspeln Sie die Karotte grob. Legen Sie die Tortillas auf ein Brett und bestreichen Sie diese mit Hummus. Lassen Sie am Rand etwas Platz."],
            ["body", "Verteilen Sie Salat und Gemüse auf der unteren Hälfte. Geben Sie wenig Zitronensaft und nach Wunsch Kräuter dazu. Würzen Sie sparsam. Klappen Sie zuerst die beiden Seiten nach innen und rollen Sie den Wrap von unten auf. Füllen Sie ihn nicht zu stark, damit er geschlossen bleibt. Halbieren Sie die fertigen Wraps und richten Sie diese auf einem Teller an."],
        ],
    },
    {
        "id": "D", "title": "Mit einfachen Skizzen beginnen", "shortTitle": "Zeichnen",
        "filename": "D_Zeichnen_Start.docx",
        "description": "Ein ruhiges Informationsblatt für Menschen, die Alltagsgegenstände zeichnerisch genauer beobachten möchten.",
        "blocks": [
            ["body", "Zum Zeichnen brauchen Sie zunächst nur Papier, einen Bleistift und etwas Zeit. Eine Skizze muss nicht fertig oder besonders schön aussehen. Sie hilft Ihnen, genauer hinzusehen und eine Idee festzuhalten. Wählen Sie für den Anfang einen Gegenstand aus Ihrer Umgebung. Eine Tasse, ein Schuh oder eine Zimmerpflanze bietet bereits genügend Formen zum Beobachten."],
            ["heading", "Erst schauen dann zeichnen"],
            ["body", "Betrachten Sie den Gegenstand aus einer festen Position. Welche Grundformen erkennen Sie? Eine Tasse lässt sich beispielsweise aus einem Oval, zwei Seitenlinien und einem Bogen aufbauen. Beginnen Sie mit leichten Strichen. Prüfen Sie die Grössenverhältnisse, bevor Sie kleine Einzelheiten ergänzen."],
            ["body", "Achten Sie darauf, wo Licht auf den Gegenstand fällt. Dunklere Stellen können Sie mit lockeren Strichen andeuten. Zeichnen Sie lieber mehrere kurze Versuche, statt lange an einer einzigen Linie zu arbeiten."],
            ["heading", "Eine kurze Zeichenübung"],
            ["body", "Stellen Sie Ihren Gegenstand gut sichtbar auf den Tisch. Arbeiten Sie anschliessend die folgenden Schritte durch."],
            ["list", "Betrachten Sie den Gegenstand zuerst eine halbe Minute."],
            ["list", "Zeichnen Sie die wichtigsten Grundformen mit wenig Druck."],
            ["list", "Ergänzen Sie zwei oder drei auffällige Einzelheiten."],
            ["list", "Deuten Sie mit Strichen eine dunklere Fläche an."],
            ["body", "Vergleichen Sie am Schluss Zeichnung und Gegenstand. Wählen Sie eine Stelle, die Sie beim nächsten Versuch genauer beobachten möchten. Bewahren Sie Ihre Skizzen auf: Veränderungen werden über mehrere Versuche sichtbar."],
        ],
    },
]


def set_font(style, size=11, bold=False, family="Aptos"):
    style.font.name = family
    style.font.size = Pt(size)
    style.font.bold = bold
    style.font.color.rgb = RGBColor(0, 0, 0)
    rpr = style.element.get_or_add_rPr()
    fonts = rpr.find(qn("w:rFonts"))
    if fonts is None:
        fonts = OxmlElement("w:rFonts")
        rpr.append(fonts)
    for name in ("ascii", "hAnsi", "eastAsia", "cs"):
        fonts.set(qn(f"w:{name}"), family)
    for attr in ("asciiTheme", "hAnsiTheme", "eastAsiaTheme", "cstheme"):
        fonts.attrib.pop(qn(f"w:{attr}"), None)
    lang = rpr.find(qn("w:lang"))
    if lang is None:
        lang = OxmlElement("w:lang")
        rpr.append(lang)
    lang.set(qn("w:val"), "de-CH")


def base_document(formatted=False):
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21), Cm(29.7)
    sec.top_margin = sec.bottom_margin = sec.left_margin = sec.right_margin = Cm(1.27)
    sec.header_distance = sec.footer_distance = Cm(0.6)
    # Remove the bundled template's decorative title border everywhere.
    for st in doc.styles:
        for border in list(st.element.iter(qn("w:pBdr"))):
            border.getparent().remove(border)
    for name in ("Normal", "Title", "Heading 1", "Heading 2", "List Bullet", "Caption"):
        st = doc.styles[name]
        set_font(st)
        st.paragraph_format.line_spacing = 1.5
        st.paragraph_format.space_before = Pt(0)
        st.paragraph_format.space_after = Pt(0)
        st.paragraph_format.keep_with_next = False
        st.paragraph_format.widow_control = True
    # These style definitions must stay usable in the starters: the learners
    # apply them themselves. Applying Title to a starter must visibly work.
    set_font(doc.styles["Title"], 22, True)
    doc.styles["Title"].paragraph_format.space_after = Pt(12)
    doc.styles["Title"].paragraph_format.keep_with_next = True
    set_font(doc.styles["Heading 1"], 13, True)
    doc.styles["Heading 1"].paragraph_format.space_before = Pt(10)
    doc.styles["Heading 1"].paragraph_format.space_after = Pt(4)
    doc.styles["Heading 1"].paragraph_format.keep_with_next = True
    # A named paragraph style keeps the exercise identical on German Word installations.
    heading = doc.styles.add_style("Überschrift", WD_STYLE_TYPE.PARAGRAPH)
    heading.base_style = doc.styles["Heading 1"]
    heading.next_paragraph_style = doc.styles["Normal"]
    heading.quick_style = True
    heading.hidden = False
    heading.priority = 2
    set_font(heading, 13, True)
    heading.paragraph_format.line_spacing = 1.5
    outline = OxmlElement("w:outlineLvl")
    outline.set(qn("w:val"), "0")
    heading.element.get_or_add_pPr().append(outline)
    if not formatted:
        normal = doc.styles["Normal"]
        set_font(normal, 13, family="Times New Roman")
        normal.paragraph_format.line_spacing = 1.0
    if formatted:
        doc.styles["Normal"].paragraph_format.space_after = Pt(6)
        doc.styles["List Bullet"].paragraph_format.space_after = Pt(2)
        doc.styles["List Bullet"].paragraph_format.left_indent = Cm(0.45)
        doc.styles["List Bullet"].paragraph_format.first_line_indent = Cm(-0.25)
        set_font(doc.styles["Caption"], 9)
        doc.styles["Caption"].paragraph_format.line_spacing = 1.2
    doc.core_properties.author = "BFF Bern"
    doc.core_properties.subject = "Word Werkstatt Woche 49"
    doc.core_properties.keywords = "Word, KW49, Microsoft 365, Desktop, Lernmaterial"
    doc.core_properties.comments = ""
    return doc


def bullet_numbering(doc):
    """Ensure our sample uses a real editable Word bullet list."""
    root = doc.part.numbering_part.element
    abstract = OxmlElement("w:abstractNum")
    abstract.set(qn("w:abstractNumId"), "49")
    lvl = OxmlElement("w:lvl"); lvl.set(qn("w:ilvl"), "0")
    for tag, val in (("start", "1"), ("numFmt", "bullet"), ("lvlText", "•"), ("lvlJc", "left")):
        el = OxmlElement(f"w:{tag}"); el.set(qn("w:val"), val); lvl.append(el)
    pp = OxmlElement("w:pPr")
    ind = OxmlElement("w:ind"); ind.set(qn("w:left"), "255"); ind.set(qn("w:hanging"), "142")
    pp.append(ind); lvl.append(pp); abstract.append(lvl); root.append(abstract)
    num = OxmlElement("w:num"); num.set(qn("w:numId"), "49")
    aid = OxmlElement("w:abstractNumId"); aid.set(qn("w:val"), "49")
    num.append(aid); root.append(num)


def make_bullet(p):
    ppr = p._p.get_or_add_pPr()
    numpr = OxmlElement("w:numPr")
    ilvl = OxmlElement("w:ilvl"); ilvl.set(qn("w:val"), "0")
    numid = OxmlElement("w:numId"); numid.set(qn("w:val"), "49")
    numpr.append(ilvl); numpr.append(numid); ppr.append(numpr)


def add_square_picture(paragraph, image_path, width_cm=6.0):
    """Anchor at this paragraph, right of the column; square wrap, moves with text."""
    inline = paragraph.add_run().add_picture(str(image_path), width=Cm(width_cm))._inline
    cx, cy = inline.extent.cx, inline.extent.cy
    anchor = parse_xml(f'''<wp:anchor {nsdecls('wp')} distT="91440" distB="91440" distL="137160" distR="0" simplePos="0" relativeHeight="251658240" behindDoc="0" locked="0" layoutInCell="1" allowOverlap="0">
      <wp:simplePos x="0" y="0"/>
      <wp:positionH relativeFrom="column"><wp:align>right</wp:align></wp:positionH>
      <wp:positionV relativeFrom="paragraph"><wp:posOffset>0</wp:posOffset></wp:positionV>
      <wp:extent cx="{cx}" cy="{cy}"/>
      <wp:effectExtent l="0" t="0" r="0" b="0"/>
      <wp:wrapSquare wrapText="bothSides"/>
    </wp:anchor>''')
    for child in list(inline):
        if child.tag in (qn("wp:docPr"), qn("wp:cNvGraphicFramePr"), qn("a:graphic")):
            anchor.append(child)
    pr = anchor.find(qn("wp:docPr"))
    pr.set("descr", "Beispielbild zum Thema Smartphonefotografie")
    inline.getparent().replace(inline, anchor)


def add_credit_link(paragraph, label, url):
    link = OxmlElement("w:hyperlink")
    link.set(qn("r:id"), paragraph.part.relate_to(url, RT.HYPERLINK, is_external=True))
    run = paragraph.add_run(label)
    run.underline = True
    run.font.color.rgb = RGBColor.from_string("175B65")
    link.append(run._r)
    paragraph._p.append(link)


def build_topic(topic, formatted=False, image_path=None, credit=None, broken=False):
    doc = base_document(formatted=formatted)
    bullet_numbering(doc)
    doc.core_properties.title = topic["title"]
    # The starter intentionally gives learners the title as plain text.
    title = doc.add_paragraph(topic["title"], "Title" if formatted else "Normal")
    if broken:
        title.style = doc.styles["Normal"]
    heading_index = 0
    body_after_heading = False
    for kind, text in topic["blocks"]:
        if kind == "heading":
            heading_index += 1
            body_after_heading = True
            p = doc.add_paragraph(text, "Überschrift" if formatted else "Normal")
        elif kind == "list":
            p = doc.add_paragraph(("- " if broken else "") + text,
                                  "List Bullet" if formatted and not broken else "Normal")
            if formatted and not broken:
                make_bullet(p)
        else:
            p = doc.add_paragraph()
            if formatted and image_path and not broken:
                for part in re.split(r"(Wechsel des Standorts|Hintergrund)", text):
                    run = p.add_run(part)
                    if part in ("Wechsel des Standorts", "Hintergrund"):
                        run.bold = True
            else:
                p.add_run(text)
            if formatted and image_path and heading_index == 2 and body_after_heading:
                add_square_picture(p, image_path)
            if broken and body_after_heading and heading_index == 1:
                p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            if broken and body_after_heading and heading_index == 2:
                for run in p.runs:
                    run.font.size = Pt(15)
            body_after_heading = False
    if formatted and image_path and credit:
        p = doc.add_paragraph(style="Caption")
        if isinstance(credit, dict):
            p.add_run("Bild: " + credit["author"] + " · ")
            add_credit_link(p, "Wikimedia Commons", credit["sourceUrl"])
            p.add_run(" · ")
            add_credit_link(p, credit["license"], credit["licenseUrl"])
            p.add_run(".")
        else:
            p.add_run("Bild: " + credit)
        p.paragraph_format.space_before = Pt(8)
    return doc


def own_topic_scaffold():
    doc = base_document()
    doc.core_properties.title = "Mein eigenes Thema"
    content = [
        ("Normal", "Mein eigenes Thema"),
        ("Normal", "Ersetzen Sie diese Zeilen durch Ihren eigenen Inhalt. Schreiben Sie insgesamt ungefähr 180 bis 220 Wörter. Verwenden Sie ein Thema, zu dem Sie bereits genügend Informationen und ein passendes Bild haben."),
        ("Normal", "Stellen Sie Ihr Thema in vier bis fünf Sätzen vor. Für wen ist Ihre Informationsseite gedacht? Was sollte diese Person zuerst wissen?"),
        ("Normal", "Erste Zwischenüberschrift"),
        ("Normal", "Erklären Sie einen wichtigen Teil Ihres Themas in einem oder zwei kurzen Absätzen. Formulieren Sie verständlich und verwenden Sie konkrete Beispiele."),
        ("Normal", "Zweite Zwischenüberschrift"),
        ("Normal", "Ergänzen Sie einen weiteren hilfreichen Teil Ihres Themas. An dieser Stelle fügen Sie später Ihr Bild ein und lassen den Text daneben weiterlaufen."),
        ("Normal", "Erster Punkt Ihrer Liste"),
        ("Normal", "Zweiter Punkt Ihrer Liste"),
        ("Normal", "Dritter Punkt Ihrer Liste"),
        ("Normal", "Vierter Punkt Ihrer Liste"),
        ("Normal", "Schliessen Sie Ihre Informationsseite mit einem kurzen Hinweis ab. Prüfen Sie, ob alle Angaben verständlich und sachlich richtig sind."),
    ]
    for style, text in content:
        doc.add_paragraph(text, style)
    return doc


def layout_practice():
    doc = base_document(formatted=True)
    doc.core_properties.title = "P6 · Zwei Bilder, zwei Textumbrüche"
    doc.add_paragraph("Zwei Bilder, zwei Textumbrüche", "Title")
    doc.add_paragraph("Verwenden Sie für beide Abschnitte dasselbe Foto. Dann sehen Sie, welchen Unterschied der Textumbruch macht.")
    for title in ("Bild A · Mit Text in Zeile", "Bild B · Quadrat"):
        doc.add_paragraph(title, "Überschrift")
        doc.add_paragraph("Dieses Foto zeigt ein Detail aus meinem Thema. Ich setze mein Bild direkt vor das erste Wort dieses Absatzes. Beim Lesen achte ich darauf, wo die erste Zeile beginnt und ob mehrere Zeilen neben dem Bild Platz haben. Unter dem Foto nutzt der Text wieder die ganze Breite der Seite.")
    return doc


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--image", type=Path)
    parser.add_argument("--credit", default="")
    args = parser.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    metadata = []
    for topic in TOPICS:
        plain = "\n\n".join([topic["title"]] + [text for _, text in topic["blocks"]])
        count = len(re.findall(r"\S+", plain))
        if not 180 <= count <= 220:
            raise ValueError(f"Topic {topic['id']}: {count} words; expected 180–220")
        build_topic(topic).save(OUT / topic["filename"])
        metadata.append({**topic, "wordCount": count, "plainText": plain})
    layout_practice().save(OUT / "P6_Bildvergleich.docx")
    own_topic_scaffold().save(OUT / "E_Eigenes_Thema_Start.docx")
    build_topic(TOPICS[0], formatted=True, broken=True).save(OUT / "W5_Formatierung_pruefen.docx")
    if args.image:
        if not args.image.is_file():
            raise FileNotFoundError(args.image)
        photos = json.loads((Path(__file__).with_name("media-sources.json")).read_text())["photos"]
        credit = args.credit or next((p for p in photos if Path(p["file"]).name == args.image.name), "")
        build_topic(TOPICS[0], formatted=True, image_path=args.image, credit=credit).save(OUT / "A_Smartphonefotos_Beispiel.docx")
    payload = {
        "submissionFilename": "Word_KW49_Nachname_Vorname.docx",
        "language": "de-CH", "topics": metadata,
        "ownTopic": {"id": "E", "title": "Mein eigenes Thema", "filename": "E_Eigenes_Thema_Start.docx"},
        "repairTask": {
            "filename": "W5_Formatierung_pruefen.docx",
            "errors": [
                "Haupttitel ist ein normaler Absatz statt des Stils Titel",
                "Erster Absatz unter Licht und Bildausschnitt ist rechtsbündig statt linksbündig",
                "Erster Absatz unter Vor dem Auslösen hat Schriftgrösse 15 statt 11",
                "Vier Listenzeilen haben getippte Bindestriche statt einer echten Word Aufzählung",
            ],
        },
    }
    (OUT / "topics.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"output": str(OUT), "topics": [{"id": t["id"], "words": t["wordCount"]} for t in metadata], "example": bool(args.image)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
