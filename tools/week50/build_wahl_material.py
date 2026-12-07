"""Rebuild the editable repair exercise and the illustrations for W3 through W6."""
from html import escape
from pathlib import Path

from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor


OUT = Path(__file__).resolve().parents[2] / "dist/assets/week50/material"
INK = "#183c3f"
TEAL = "#075c58"
MUTED = "#395858"
EDGE = "#a9c6c3"
PALE = "#e5f2ef"
BLUE = "#135a86"
GREY = "#eef3f3"
WHITE = "#ffffff"


def box(x, y, w, h, fill=WHITE, stroke="none", radius=0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'


def label(x, y, content, size=27, weight=400, color=INK, align="start"):
    return f'<text x="{x}" y="{y}" text-anchor="{align}" font-family="Arial, Helvetica, sans-serif" font-size="{size}" font-weight="{weight}" fill="{color}">{escape(content)}</text>'


def rule(x, y, x2, color=EDGE):
    return f'<path d="M{x},{y} H{x2}" stroke="{color}" stroke-width="2"/>'


def save(name, alt, width, height, elements):
    source = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
              f'viewBox="0 0 {width} {height}" role="img" aria-labelledby="title"><title>{escape(alt)}</title>'
              + ''.join(elements) + '</svg>\n')
    (OUT / f'wahl-{name}.svg').write_text(source, encoding='utf-8')


def page_pair(name, title, heading, tops, excerpts, feet):
    pieces = []
    for i, x in enumerate((14, 366)):
        pieces.extend([box(x, 12, 328, 410, WHITE, EDGE, 3),
                       label(x+20, 47, heading, 19, 400, MUTED),
                       rule(x+20, 57, x+308), label(x+20, 98, tops[i], 30, 700, TEAL)])
        for j, row in enumerate(excerpts[i]):
            pieces.append(label(x+20, 137+32*j, row, 21))
        pieces.extend([rule(x+20, 369, x+308), label(x+20, 402, feet[i], 21, 400, MUTED)])
    save(name, title, 710, 436, pieces)


def timetable_excerpt(name, title, headings, values, colours, widths,
                      header_fill=TEAL, header_ink=WHITE, bold_first=True):
    total = sum(widths)
    x0, y0, head_h, row_h = 12, 16, 54, 56
    elements = []
    for r, row in enumerate([headings, *values]):
        pos_y = y0 if r == 0 else y0 + head_h + (r - 1)*row_h
        pos_x = x0
        for col, (value, w) in enumerate(zip(row, widths)):
            background = header_fill if r == 0 else colours[r-1][col]
            h = head_h if r == 0 else row_h
            elements.extend([box(pos_x, pos_y, w, h, background, EDGE),
                             label(pos_x+13, pos_y+36, value, 26,
                                   700 if r == 0 or (bold_first and col == 0) else 400,
                                   header_ink if r == 0 else INK)])
            pos_x += w
    save(name, title, total+24, head_h+row_h*len(values)+32, elements)


def make_illustrations():
    save("weg-adresse", "Zieladresse als ein Absatz mit zwei Zeilenwechseln", 680, 190, [
        box(12, 12, 656, 166, WHITE, EDGE, 4), label(38, 60, "Werkraum", 30),
        label(193, 60, "↵", 32, 700, BLUE), label(38, 112, "Musterweg 4", 30),
        label(220, 112, "↵", 32, 700, BLUE), label(38, 160, "3000 Bern", 30),
        label(188, 160, "¶", 31, 700, BLUE)])
    page_pair("weg-seiten", "Zwei getrennte Wegbeschreibungen mit gleicher Kopfzeile und fortlaufender Seitenzahl",
              "Orientierung im Schulhaus", ("Hinweg", "Rückweg"),
              (("Werkraum", "Musterweg 4", "3000 Bern", "", "1. Vom Eingang zur Treppe", "2. Ein Stockwerk hinauf", "3. Rechts durch die blaue Tür"),
               ("1. Durch die blaue Tür", "", "2. Links zur Treppe,", "    ein Stockwerk hinunter", "", "3. Durch den Gang", "    bis zum Haupteingang")),
              ("Mira Beispiel · Seite 1", "Mira Beispiel · Seite 2"))
    timetable_excerpt("tausch", "Zwei Unterrichtsblöcke tauschen die Plätze. Die Fachfarben wandern mit.",
              ("Zeit", "Montag vorher", "Montag nachher"),
              (("08.00–08.45", "Deutsch", "Englisch"), ("08.50–09.35", "Englisch", "Deutsch")),
              ((GREY, "#fde7c3", "#dceee6"), (GREY, "#dceee6", "#fde7c3")), (196, 242, 248))
    timetable_excerpt("zusatzblock", "Ausschnitt der neuen letzten Zeitzeile am Donnerstag", ("Zeit", "Mittwoch", "Donnerstag", "Freitag"),
              (("16.00–16.30", "frei", "Lernatelier", "frei"),),
              ((GREY, WHITE, "#e4eafa", WHITE),), (197, 160, 210, 145))
    save("raumhinweis", "A3-Querformat. Der Titel benennt Fach und neuen Raum, darunter stehen Wochentag und Uhrzeit.",
         710, 506, [box(9, 9, 692, 488, WHITE, EDGE),
                    box(42, 43, 128, 11, TEAL), label(43, 161, "Mathematik heute", 64, 700, TEAL),
                    label(43, 249, "in Raum 214", 79, 700, INK),
                    rule(44, 328, 663), label(45, 393, "Dienstag", 38, 700),
                    label(45, 451, "10.30–11.15 Uhr", 38)])
    save("raumkorrektur", "Zweite Fassung. Nun stehen im Titel Raum 218 und darunter 11.20 bis 12.05 Uhr.",
         710, 344, [box(9, 9, 692, 326, WHITE, EDGE), label(38, 89, "Mathematik heute", 49, 700, TEAL),
                    label(38, 158, "in Raum 218", 68, 700), rule(40, 213, 663),
                    label(40, 260, "Dienstag", 32, 700), label(40, 307, "11.20–12.05 Uhr", 32)])
    save("ausleihe-raeume", "Heute erfolgen Abholung und Rückgabe in Raum 21. Für das letzte Semester steht weiterhin Raum 12.",
         710, 254, [box(12, 12, 686, 230, WHITE, EDGE, 3),
                    label(33, 58, "Aktuell", 27, 700, TEAL), label(33, 99, "Abholung in Raum 21", 29),
                    label(33, 139, "Rückgabe in Raum 21", 29), rule(33, 163, 672),
                    label(33, 213, "Letztes Semester", 25, 700, MUTED), label(310, 213, "Raum 12", 29)])
    timetable_excerpt("ausleihe-tabelle", "Rückgabeliste mit drei Geräten und der passenden Kontrolle.",
              ("Gerät", "Vor der Rückgabe"), (("Laptop", "Ladekabel dazulegen"), ("Kamera", "Speicherkarte prüfen"), ("Mikrofon", "Kabel einrollen")),
              ((WHITE, WHITE), (WHITE, WHITE), (WHITE, WHITE)), (217, 458),
              header_fill='#e4eeeb', header_ink=INK, bold_first=False)
    pages = []
    for i, left in enumerate((14, 366)):
        pages.extend([box(left, 10, 328, 383, WHITE, EDGE, 3),
                      label(left+18, 66, ("Geräte ausleihen", "Rückgabe prüfen")[i], 29, 700),
                      rule(left+18, 337, left+309), label(left+18, 371, f"Geräteausleihe · Seite {i+1}", 20)])
    for j, (value, strong) in enumerate((("Ausgabestelle", True), ("Medienraum", False),
                              ("Beispielweg 5", False), ("3000 Bern", False), ("", False),
                              ("Aktuell: Raum 21", False), ("Früher: Raum 12", False))):
        pages.append(label(33, 103+j*30, value, 21, 700 if strong else 400))
    for j, lines in enumerate((("Gerät", "Vor der Rückgabe", ""), ("Laptop","Ladekabel", "dazulegen"),
                             ("Kamera","Speicherkarte", "prüfen"), ("Mikrofon","Kabel", "einrollen"))):
        y=90+j*55
        shade = "#e4eeeb" if j == 0 else WHITE
        pages.extend([box(382, y, 100, 55, shade, EDGE), box(482,y,195,55,shade, EDGE),
                      label(389, y+29, lines[0], 20, 700 if j==0 else 400),
                      label(489, y+25, lines[1], 20, 700 if j==0 else 400),
                      label(489, y+48, lines[2], 20)])
    save("ausleihe-endstand", "Blatt 1 enthält die Adresse und die Raumangaben. Blatt 2 beginnt mit der Rückgabeliste.", 710, 407, pages)
    save("ausleihe-fuss", "In der Fusszeile steht auf Blatt eins Seite 1 und auf Blatt zwei Seite 2. Alle Zeichen sind gleich gross.",
         700, 208, [box(12, 10, 676, 84, WHITE, EDGE, 3), label(33, 62, "Geräteausleihe · Seite 1", 30, 400, INK),
                    box(12, 114, 676, 84, WHITE, EDGE, 3), label(33, 166, "Geräteausleihe · Seite 2", 30, 400, INK)])


def repair_starter():
    # Paragraph breaks in the address, three empty paragraphs above the list,
    # two outdated rooms and a typed 18-point page number are intentional tasks.
    doc = Document()
    doc.core_properties.title = "Geräte ausleihen"
    doc.core_properties.author = "MedienInfoLab"
    doc.core_properties.comments = ""
    doc.core_properties.language = 'de-CH'
    sec = doc.sections[0]
    sec.page_height, sec.page_width = Cm(29.7), Cm(21.0)
    sec.top_margin, sec.bottom_margin = Cm(2.4), Cm(2.15)
    sec.left_margin = sec.right_margin = Cm(2.65)
    for name, size in (('Normal', 11), ('Title', 25), ('Heading 1', 16)):
        style = doc.styles[name]
        style.font.name = 'Aptos'
        style.font.size = Pt(size)
        style.font.color.rgb = RGBColor.from_string('183C3F')
        style.font.bold = name != 'Normal'
        style.paragraph_format.line_spacing = 1.2
        style.paragraph_format.space_after = Pt(5 if name == 'Normal' else 9)
        for border in style._element.xpath('./w:pPr/w:pBdr'):
            border.getparent().remove(border)
        props = style._element.get_or_add_rPr()
        fonts = props.rFonts
        for k in ('asciiTheme', 'hAnsiTheme', 'eastAsiaTheme', 'cstheme'):
            fonts.attrib.pop(qn('w:' + k), None)
        language = OxmlElement('w:lang')
        language.set(qn('w:val'), 'de-CH')
        props.append(language)
    fp = sec.footer.paragraphs[0]
    for val, size in [('Geräteausleihe · Seite ', 9), ('1', 18)]:
        run = fp.add_run(val)
        run.font.name = 'Aptos'
        run.font.size = Pt(size)
    doc.add_paragraph('Geräte ausleihen', 'Title')
    doc.add_paragraph('Ausgabestelle', 'Heading 1')
    for part in ('Medienraum', 'Beispielweg 5', '3000 Bern'):
        doc.add_paragraph(part)
    doc.add_paragraph('Wo erhalten Sie Ihr Gerät?', 'Heading 1')
    for line in ('Abholung am Vormittag in Raum 12.', 'Rückgabe am Nachmittag in Raum 12.',
                 'Im letzten Semester war die Ausgabe in Raum 12.'):
        doc.add_paragraph(line)
    for _ in range(3):
        doc.add_paragraph()
    doc.add_paragraph('Rückgabe prüfen', 'Heading 1')
    table = doc.add_table(rows=3, cols=2)
    table.style = 'Table Grid'
    table.autofit = False
    for col, width in zip(table.columns, (4.8, 10.9)):
        col.width = Cm(width)
        for cell in col.cells:
            cell.width = Cm(width)
    for i, row in enumerate((('Gerät', 'Vor der Rückgabe'), ('Laptop', 'Ladekabel dazulegen'), ('Kamera', 'Speicherkarte prüfen'))):
        for cell, value in zip(table.rows[i].cells, row):
            p=cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(4)
            p.paragraph_format.space_after = Pt(4)
            run=p.add_run(value)
            if i == 0:
                shade=OxmlElement('w:shd')
                shade.set(qn('w:fill'), 'E4EEEB')
                cell._tc.get_or_add_tcPr().append(shade)
                run.bold=True
    doc.save(OUT/'wahl-Infoblatt_Start.docx')


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    make_illustrations()
    repair_starter()
