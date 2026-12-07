"""Build the Word workshop's editable documents, PDFs and rendered teaching examples.

Requirements: python-docx, PyMuPDF, Pillow, LibreOffice (soffice).
Run: python build_material.py --out dist/assets/week50/material
"""
import argparse
import io
import shutil
import subprocess
import tempfile
from pathlib import Path

import fitz
from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor
from PIL import Image, ImageDraw, ImageFont

INK = "203543"
ACCENT = "086762"
RULE = "B6CFCD"
MUTED = "435B64"
WIDTHS = (4.5, 6.9, 6.9, 6.9, 6.9, 6.9)
ADDRESS = ("Mira Beispiel", "Lindenweg 8", "3000 Bern")
THOUGHTS = (
    "Letzte Woche haben wir in der Schule den Umgang mit Word geübt. Ich kann jetzt einen Text übersichtlich gestalten.",
    "Besonders praktisch finde ich die Arbeit mit Tabellen. Damit kann ich meinen Stundenplan selbst anpassen.",
)
CHECKS = ("In diesem Arbeitsblatt prüfe ich zuerst die unsichtbaren Zeichen.", "Am Ende exportiere ich mein Arbeitsblatt als PDF.")
EXPANSION = "Meinen fertigen Plan speichere ich als PDF."
ROOMS = (
    "08.30 Uhr – Deutsch – Raum 203",
    "09.30 Uhr – Mathematik – Raum 203",
    "10.30 Uhr – Englisch – Raum 203",
)
LAST_WEEK = "Rückblick: Letzten Donnerstag war der Kurs in Raum 203."
MEETINGS = (
    "08.15 Uhr – Treffpunkt: Empfang",
    "10.15 Uhr – Treffpunkt: Empfang",
    "13.15 Uhr – Treffpunkt: Empfang",
)
COMMANDS = (
    ("Das möchte ich tun", "So geht es in Word"),
    ("Einen neuen Absatz beginnen", "Enter"),
    ("In demselben Absatz auf einer neuen Zeile weiterschreiben", "Shift + Enter"),
    ("Auf einer neuen Seite beginnen", "Ctrl + Enter"),
    ("Formatierungszeichen anzeigen", "Klicken Sie unter «Start» auf ¶."),
    ("Rückgängig machen", "Mit Ctrl + Z mache ich den letzten Schritt rückgängig."),
)
WEEK = (
    ("Zeit", "Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag"),
    ("08.00–08.45", "Deutsch", "Mathematik", "Englisch", "Deutsch", "Mathematik"),
    ("08.50–09.35", "Englisch", "Mathematik", "Informatik", "Deutsch", "Berufswahl"),
    ("09.55–11.30", "Mathematik", "Sport", "Informatik", "Berufswahl", "Englisch"),
    ("11.30–12.30", "Mittagspause", "", "", "", ""),
    ("12.30–14.00", "Informatik", "Deutsch", "Berufswahl", "Sport", "Deutsch"),
    ("14.15–15.45", "Sport", "frei", "Mathematik", "Englisch", "frei"),
)
COLOURS = {
    "Deutsch": "F8E1BB", "Englisch": "DDEADE", "Mathematik": "D8E9F6",
    "Informatik": "DDE3F6", "Sport": "D7F0EB", "Berufswahl": "F3DDE7",
    "frei": "FFFFFF", "Mittagspause": "ECF1F0",
}

def element(tag, **attrs):
    el = OxmlElement('w:' + tag)
    for key, value in attrs.items():
        el.set(qn('w:' + key), str(value))
    return el

def font(obj, pt=11, colour=INK, bold=False):
    obj.font.name = 'Aptos'
    obj.font.size = Pt(pt)
    obj.font.color.rgb = RGBColor.from_string(colour)
    obj.font.bold = bold
    rpr = obj._element.get_or_add_rPr()
    fonts = rpr.rFonts
    for which in ('asciiTheme', 'hAnsiTheme', 'cstheme', 'eastAsiaTheme'):
        fonts.attrib.pop(qn('w:' + which), None)
    for which in ('ascii', 'hAnsi', 'cs', 'eastAsia'):
        fonts.set(qn('w:' + which), 'Aptos')

def text(p, content, pt=11, colour=INK, bold=False):
    run = p.add_run(content)
    font(run, pt, colour, bold)
    return run

def paragraph(doc, value):
    return doc.add_paragraph(value)

def heading(doc, value, level=1):
    return doc.add_paragraph(value, 'Title' if level == 0 else 'Heading ' + str(level))

def line(p, side='bottom', colour=RULE):
    ppr = p._p.get_or_add_pPr()
    borders = ppr.find(qn('w:pBdr'))
    if borders is None:
        borders = element('pBdr')
        ppr.append(borders)
    borders.append(element(side, val='single', sz=7, space=6, color=colour))

def set_section(sec, fmt='A4', landscape=False, narrow=False):
    dimensions = (29.7, 42.0) if fmt == 'A3' else (21.0, 29.7)
    w, h = dimensions[::-1] if landscape else dimensions
    sec.orientation = WD_ORIENT.LANDSCAPE if landscape else WD_ORIENT.PORTRAIT
    sec.page_width, sec.page_height = Cm(w), Cm(h)
    margin = 1.27 if narrow else 2.54
    sec.top_margin = sec.bottom_margin = sec.left_margin = sec.right_margin = Cm(margin)
    sec.header_distance = sec.footer_distance = Cm(.5 if narrow else 1.1)

def base(title, **section):
    doc = Document()
    doc.core_properties.title = title
    doc.core_properties.author = 'MediaInfoLab'
    doc.core_properties.language = 'de-CH'
    doc.core_properties.comments = ''
    settings = doc.settings.element
    settings.append(element('updateFields', val='true'))
    sec = doc.sections[0]
    set_section(sec, **section)
    normal = doc.styles['Normal']
    font(normal)
    loc = normal._element.get_or_add_rPr()
    loc.append(element('lang', val='de-CH'))
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.line_spacing = 1.5
    for style, size, before, after, colour in [
        ('Title', 30, 0, 16, INK), ('Heading 1', 17, 11, 4, ACCENT), ('Heading 2', 14, 8, 3, ACCENT)
    ]:
        s = doc.styles[style]
        font(s,size,colour,True)
        s.paragraph_format.space_before, s.paragraph_format.space_after = Pt(before), Pt(after)
        s.paragraph_format.line_spacing = 1.12
        borders = s._element.get_or_add_pPr().find(qn('w:pBdr'))
        if borders is not None:
            borders.getparent().remove(borders)
    return doc

def row_colour(cell, value):
    cell._tc.get_or_add_tcPr().append(element('shd', fill=value, val='clear', color='auto'))

def table_setup(t, widths, padding):
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    t.style = 'Table Grid'
    pr = t._tbl.tblPr
    width = pr.find(qn('w:tblW'))
    width.set(qn('w:type'), 'dxa')
    width.set(qn('w:w'),str(round(Cm(sum(widths)).twips)))
    b = element('tblBorders')
    for edge in ('top','left','bottom','right','insideH','insideV'):
        b.append(element(edge, val='single', sz=6, color='BAD0D1'))
    pr.append(b)
    margins = element('tblCellMar')
    for edge, val in zip(('top','bottom','left','right'), padding):
        margins.append(element(edge, w=val, type='dxa'))
    pr.append(margins)
    for col, width in zip(t.columns, widths):
        col.width = Cm(width)
        for cell in col.cells:
            cell.width = Cm(width)
    t.rows[0]._tr.get_or_add_trPr().append(element('tblHeader', val='true'))
    for row in t.rows:
        row._tr.get_or_add_trPr().append(element('cantSplit'))

def cell_text(cell, content, pt, bg, bold=False, centered=False, colour=INK):
    row_colour(cell, bg)
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.line_spacing = 1.15
    if centered:
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    text(p, content, pt, colour, bold)

def header_footer(doc):
    sec = doc.sections[0]
    hp = sec.header.paragraphs[0]
    fp = sec.footer.paragraphs[0]
    for p in (hp,fp):
        p.paragraph_format.line_spacing = 1
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.space_before = Pt(0)
    text(hp,'Medien und Informatik · Word-Werkstatt', 9, MUTED)
    text(fp,'Mira Beispiel · Seite ', 9, MUTED)
    for part in (element('fldChar', fldCharType='begin'), element('instrText'),
                 element('fldChar', fldCharType='separate'), element('t'), element('fldChar', fldCharType='end')):
        r = text(fp, '', 9, MUTED)
        if part.tag == qn('w:instrText'):
            part.set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')
            part.text = ' PAGE '
        if part.tag == qn('w:t'):
            part.text = '1'
        r._r.append(part)

def wordhelp(stage='start'):
    doc = base('Arbeitsblatt · Meine Word-Hilfe')
    heading(doc, 'Arbeitsblatt · Meine Word-Hilfe', 0)
    heading(doc, 'Adresse schreiben')
    if stage == 'start':
        paragraph(doc,'   '.join(ADDRESS))
    else:
        p = paragraph(doc, ADDRESS[0])
        for part in ADDRESS[1:]:
            p.add_run('   ').add_break()
            p.add_run(part)
    heading(doc, 'Gedanken trennen')
    for thought in ([' '.join(THOUGHTS)] if stage == 'start' else THOUGHTS):
        paragraph(doc, thought)
    heading(doc, 'Meine Kontrolle')
    for value in CHECKS:
        paragraph(doc, value.replace('Arbeitsblatt', 'Merkblatt') if stage == 'final' else value)
    if stage not in ('start', 'before_expansion'):
        paragraph(doc,EXPANSION)
    if stage != 'start':
        doc.add_page_break()
    heading(doc,'Meine Word-Befehle')
    if stage in ('start', 'p1', 'before_expansion'):
        doc.add_paragraph()
    else:
        vals = list(COMMANDS if stage in ('p5','final') else COMMANDS[:4])
        if stage == 'tiprow':
            vals.append((COMMANDS[4][0], ''))
        t = doc.add_table(rows=len(vals), cols=2)
        table_setup(t, [7.96, 7.96], (100,100,130,130))
        for r, row in enumerate(vals):
            for c, val in enumerate(row):
                bg = ACCENT if r==0 else ('F2F7F6' if r%2==0 else 'FFFFFF')
                cell_text(t.cell(r,c), val, 11,bg, r==0, colour='FFFFFF' if r==0 else INK)
    if stage in ('p5','final'):
        header_footer(doc)
    return doc

def timetable(stage='start'):
    doc = base('Mein Stundenplan', fmt='A4' if stage=='start' else 'A3', landscape=stage!='start', narrow=stage!='start')
    heading(doc, 'Mein Stundenplan', 0)
    if stage == 'start':
        doc.add_paragraph()
        return doc
    rows = [list(r) for r in WEEK]
    rows[4][1:] = ['Mittagspause'] * 5
    if stage == 'row':
        rows.insert(2,['Probe','','','','',''])
    if stage == 'col':
        for i,row in enumerate(rows):
            row.append('Probe' if i==0 else '')
    if stage in ('join','split'):
        rows.append(['Hinweis','Mo','','','','Fr'] if stage=='split' else ['Hinweis','Bitte den aktuellen Plan beachten.','','','',''])
    t = doc.add_table(rows=len(rows), cols=len(rows[0]))
    widths = (4.4,5.7,5.7,5.7,5.7,5.7,5.1) if stage=='col' else WIDTHS
    table_setup(t, widths, (120,120,75,75))
    for r,row in enumerate(rows):
        t.rows[r].height = Cm(2.0 if r == 0 else 2.45)
        for c, val in enumerate(row):
            if stage == 'join' and r==len(rows)-1 and c>0:
                if c == 1:
                    target = t.cell(r,1).merge(t.cell(r,5))
                    cell_text(target,'Bitte den aktuellen Plan beachten.',18,'FFFFFF',False,True)
                continue
            v = val if stage not in ('raster','row','col') or r==0 or val=='Probe' else ''
            bg = ACCENT if r==0 else ('DDE9E8' if c==0 else COLOURS.get(v,'FFFFFF'))
            cell_text(t.cell(r,c), v, 17 if c==0 else 18, bg,
                      bold=(r==0 or c==0 or v=='Mittagspause'), centered=True, colour='FFFFFF' if r==0 else INK)
    return doc

def layout(fmt='A4', landscape=False):
    doc = base('Raumplan für Donnerstag',fmt=fmt,landscape=landscape)
    heading(doc,'Raumplan für Donnerstag',0)
    heading(doc, 'Unterricht heute')
    for lesson in ROOMS:
        paragraph(doc, lesson)
    heading(doc,'Letzte Woche')
    paragraph(doc,LAST_WEEK)
    heading(doc,'Treffpunkte')
    for appointment in MEETINGS:
        paragraph(doc,appointment)
    return doc

def version(second=False):
    doc = base('Mein Versionstest')
    heading(doc,'Mein Versionstest',0)
    paragraph(doc,'Meine neue Fassung.' if second else 'Diese Zeile hole ich zurück.')
    return doc

def font_for_image(sz, bold=False):
    path = Path('/usr/share/fonts/truetype/dejavu') / ('DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf')
    return ImageFont.truetype(str(path), sz)

def as_image(page, rect=None, scale=2):
    pix = page.get_pixmap(matrix=fitz.Matrix(scale,scale), clip=rect, alpha=False)
    return Image.frombytes('RGB', (pix.width,pix.height), pix.samples)

def find(page, needle):
    hits = page.search_for(needle)
    if not hits:
        raise ValueError(f'Missing {needle!r} on page with text {page.get_text()!r}')
    return next((hit for hit in hits if hit.y0 < .92 * page.rect.height),hits[0])

def inset_union(*rects, x0=None, x1=None, expand=12):
    result = fitz.Rect(rects[0])
    for rect in rects[1:]:
        result |= rect
    result = fitz.Rect(result.x0-expand, result.y0-expand, result.x1+expand,result.y1+expand)
    if x0 is not None: result.x0=x0
    if x1 is not None: result.x1=x1
    return result

def marked_crop(page, rect, markers):
    # PDF export correctly hides nonprinting marks. Show their positions on
    # these two teaching illustrations using the coordinates of the real text.
    scale = 3
    img = as_image(page,rect,scale)
    draw = ImageDraw.Draw(img)
    for label, symbol in markers:
        end = find(page,label)
        draw.text(((end.x1-rect.x0)*scale+4, (end.y0-rect.y0)*scale-2),
                  symbol, fill='#29629C', font=font_for_image(32))
    return img

def marked_address(page, start=False):
    """Recreate Word's nonprinting marks over the text from the actual DOCX."""
    scale = 4
    first, street, town = [find(page,part) for part in ADDRESS]
    bounds = inset_union(first,street,town,expand=11)
    bounds.y0 = first.y0-5
    if not start:
        bounds.x1 += 19
    img = as_image(page,bounds,scale)
    draw = ImageDraw.Draw(img)
    for before, after in ((first,street),(street,town)):
        # In the completed address the three trailing spaces do not print.
        stop = after.x0 if start else before.x1 + 9
        step = (stop-before.x1) / 3
        centre_y = ((before.y0 + before.height*.54)-bounds.y0)*scale
        for i in range(3):
            centre_x = (before.x1 + (i+.5)*step-bounds.x0)*scale
            draw.ellipse((centre_x-1.5,centre_y-1.5,centre_x+1.5,centre_y+1.5),fill='#21558C')
        if not start:
            draw.text(((stop-bounds.x0)*scale+2,centre_y),'↵',font=font_for_image(33),anchor='lm',fill='#21558C')
    if not start:
        draw.text(((town.x1-bounds.x0)*scale+3,(town.y0+town.height*.52-bounds.y0)*scale),'¶',
                  font=font_for_image(33),anchor='lm',fill='#21558C')
    return img

def room_matches(page):
    hits = page.search_for('Raum 203')
    assert len(hits) == 4
    rect = inset_union(find(page,'Unterricht heute'),find(page,'Rückblick:'),*hits,expand=10)
    scale = 2.8
    img = as_image(page,rect,scale).convert('RGBA')
    layer = Image.new('RGBA',img.size,(0,0,0,0))
    draw = ImageDraw.Draw(layer)
    for hit in hits:
        draw.rounded_rectangle(((hit.x0-rect.x0)*scale-2,(hit.y0-rect.y0)*scale,
                                 (hit.x1-rect.x0)*scale+2,(hit.y1-rect.y0)*scale),
                                radius=4, fill=(255,200,57,72), outline=(133,76,9,220),width=2)
    return Image.alpha_composite(img,layer).convert('RGB')

def save_img(img, dest, min_width=0, max_width=1500):
    width = min(max(img.width,min_width),max_width)
    if width != img.width:
        img = img.resize((width,round(img.height*width/img.width)),Image.Resampling.LANCZOS)
    img.save(dest, 'WEBP',quality=91,method=6)

def card(items, width=1000, pad=28):
    """Simple frames and captions, with document pixels shown at natural aspect."""
    images = []
    for title,img in items:
        inner = width-2*pad
        wt = min(img.width,inner)
        ht = round(img.height*wt/img.width)
        resized = img.resize((wt,ht),Image.Resampling.LANCZOS)
        images.append((title,resized))
    h = pad + sum(41+im.height+pad for _,im in images)
    out=Image.new('RGB',(width,h),'#EDF4F3')
    draw=ImageDraw.Draw(out)
    y=pad
    for title,img in images:
        draw.text((pad,y),title,font=font_for_image(23,True),fill='#0E5453')
        y+=40
        draw.rectangle((pad-1,y-1,width-pad+1,y+img.height+1), fill='white',outline='#BCCDCB',width=1)
        out.paste(img,(pad,y))
        y+=img.height+pad
    return out

def paper_thumbnail(page, label, width):
    """Show all four real page edges; use the same physical scale for A4 and A3."""
    image = as_image(page, scale=.96)
    canvas = Image.new('RGB',(width,round(fitz.paper_rect('a3').width*.96)+112),'#E9F1F0')
    draw = ImageDraw.Draw(canvas)
    x=(width-image.width)//2
    y=(canvas.height-67-image.height)//2+5
    draw.rectangle((x-1,y-1,x+image.width+1,y+image.height+1),outline='#A8BCBA',fill='white')
    canvas.paste(image,(x,y))
    draw.text((width/2,canvas.height-40),label,anchor='mm',font=font_for_image(25,True),fill='#104C4C')
    return canvas

def illustrate(render,out):
    word = fitz.open(render/'Wordhilfe_Muster.pdf')
    start = fitz.open(render/'Wordhilfe_Start.pdf')
    p1 = fitz.open(render/'Wordhilfe_P1.pdf')
    before_expansion = fitz.open(render/'Wordhilfe_VorErweiterung.pdf')
    p3 = fitz.open(render/'Wordhilfe_P3.pdf')
    hours = fitz.open(render/'Stundenplan_Muster.pdf')
    raster = fitz.open(render/'Stundenplan_Raster.pdf')
    v1, v2 = fitz.open(render/'Versionstest_Start.pdf'), fitz.open(render/'Versionstest_Stand2.pdf')
    pg = word[0]
    def save(name,img):
        save_img(img, out/(name+'.webp'))
    for n,p in enumerate(word):
        save('wordhilfe-s'+str(n+1),as_image(p,scale=1.7))
    save('adressblock-vorher',marked_address(start[0],start=True))
    save('adressblock',marked_address(pg))
    thought_rect = inset_union(find(pg,'Letzte Woche'),find(pg,'selbst anpassen.'),x0=60,x1=537)
    thought_rect.y0 = find(pg,'Letzte Woche').y0-5
    save('absatz',marked_crop(pg,thought_rect,[('gestalten.','¶'),('anpassen.','¶')]))
    before = start[0]
    rect = inset_union(find(before,'Am Ende exportiere ich'),find(before,'Meine Word-Befehle'),x0=60,x1=500)
    save('seitenumbruch-vorher',as_image(before,rect,2.4))
    def excerpt(page, first, last):
        rect = inset_union(find(page,first),find(page,last),x0=64,x1=398,expand=9)
        return as_image(page,rect,2.5)
    save('seitenumbruch',card([
        ('Seite 1 vor der Ergänzung',excerpt(before_expansion[0],'Am Ende exportiere','als PDF.')),
        ('Seite 1 mit dem zusätzlichen Satz',excerpt(p1[0],'Am Ende exportiere',EXPANSION)),
        ('Seite 2 beginnt weiterhin mit dieser Überschrift',excerpt(p1[1],'Meine Word-Befehle','Meine Word-Befehle')),
    ],width=900))
    for name,size,label in [('Layout_A4_Quer','a4-quer','A4 im Querformat   ·   29,7 × 21 cm'),
                            ('Layout_A3_Quer','a3-quer','A3 im Querformat   ·   42 × 29,7 cm')]:
        with fitz.open(render/(name+'.pdf')) as d:
            save(size,paper_thumbnail(d[0],label,1200))
    with fitz.open(render/'Layout_Start.pdf') as d:
        save('raumplan-start',room_matches(d[0]))
    page = p3[1]
    trect=inset_union(find(page,'Das möchte ich tun'),find(page,'ctrl + Enter'),x0=61,x1=537,expand=15)
    save('tabelle',as_image(page,trect,2.5))
    tpage=word[1]
    r=inset_union(find(tpage,'Formatierungszeichen anzeigen'),find(tpage,'rückgängig.'),x0=61,x1=537,expand=9)
    save('einfuegen',as_image(tpage,r,2.5))
    r=inset_union(find(tpage,'Rückgängig machen'),find(tpage,'rückgängig.'),x0=61,x1=537,expand=9)
    save('tipp-transfer',as_image(tpage,r,2.5))
    headers=[]
    for i,page in enumerate(word):
        top=find(page,'Medien und Informatik')
        title=find(page,'Arbeitsblatt · Meine Word-Hilfe' if i==0 else 'Meine Word-Befehle')
        clip=fitz.Rect(63,max(0,top.y0-9),page.rect.width-63,title.y1+3)
        headers.append(('Seite '+str(i+1),as_image(page,clip,2)))
    save('kopfzeile',card(headers,width=940))
    footers=[]
    for i, page in enumerate(word):
        foot = find(page,'Mira Beispiel · Seite '+str(i+1))
        crop=fitz.Rect(62,foot.y0-16,354,min(page.rect.height,foot.y1+14))
        footers.append(('Seite '+str(i+1),as_image(page,crop,2.6)))
    save('fusszeilen',card(footers,width=825))
    first=as_image(pg, inset_union(find(pg,'Arbeitsblatt · Meine Word-Hilfe'),x0=61,x1=535,expand=7),2)
    newchecks=[txt.replace('Arbeitsblatt','Merkblatt') for txt in CHECKS]
    r=inset_union(find(pg,newchecks[0]),find(pg,newchecks[1]),x0=61,x1=535,expand=10)
    after=as_image(pg,r,2)
    draw=ImageDraw.Draw(after)
    for box in pg.search_for('Merkblatt'):
        draw.line(((box.x0-r.x0)*2,(box.y1-r.y0)*2+3,(box.x1-r.x0)*2,(box.y1-r.y0)*2+3),fill='#008073',width=3)
    save('ersetzen',card([('Der Titel bleibt gleich',first),('Zwei ersetzte Wörter unter «Meine Kontrolle»',after)],width=1090))
    pg=hours[0]
    table_bottom=find(pg,WEEK[-1][0]).y1+38
    rect=fitz.Rect(22,16,pg.rect.width-22,table_bottom)
    save('stundenplan',as_image(pg,rect,1.34))
    save('stundenplan-raster',as_image(raster[0],rect,1.34))
    # Transparent column highlight: annotated image of the rendered example.
    crop=fitz.Rect(22,find(pg,'Zeit').y0-25,pg.rect.width-22,table_bottom)
    sc=1.28
    img=as_image(pg,crop,sc).convert('RGBA')
    shade=Image.new('RGBA',img.size,(0,0,0,0))
    draw=ImageDraw.Draw(shade)
    # Select the continuous time column; it remains intact next to the merged lunch cells.
    header=find(pg,'Zeit')
    centre=(header.x0+header.x1)/2
    w=Cm(WIDTHS[0]).pt
    x0=round((centre-w/2-crop.x0)*sc)
    x1=round((centre+w/2-crop.x0)*sc)
    draws=[d for d in pg.get_drawings() if d['rect'].height>40]
    y0=min((d['rect'].y0 for d in draws), default=find(pg,'Zeit').y0-20)
    y1=max((d['rect'].y1 for d in draws), default=table_bottom-6)
    draw.rectangle((x0,round((y0-crop.y0)*sc),x1,round((y1-crop.y0)*sc)),fill=(43,86,161,38),outline='#154E98',width=4)
    img=Image.alpha_composite(img,shade).convert('RGB')
    save('tabellenspalte',img)
    with fitz.open(render/'Wordhilfe_Tippzeile.pdf') as d:
        page=d[1]
        bounds=inset_union(find(page,'Auf einer neuen Seite beginnen'),find(page,'Formatierungszeichen anzeigen'),x0=61,x1=537,expand=14)
        save('tipp-zeile',as_image(page,bounds,2.5))
    with fitz.open(render/'Stundenplan_Zeile.pdf') as drow, fitz.open(render/'Stundenplan_Spalte.pdf') as dcol:
        rowpage, colpage = drow[0], dcol[0]
        rn=find(rowpage,'Probe')
        rh=find(rowpage,'Zeit')
        rh=fitz.Rect(max(rh.x0-67,14),rh.y0-22,rh.x0+345,rn.y1+33)
        cn=find(colpage,'Probe')
        fr=find(colpage,'Freitag')
        cr=fitz.Rect(fr.x0-52,fr.y0-22,min(cn.x1+84,colpage.rect.width-15),fr.y1+45)
        save('zeile-spalte',card([('Probezeile unter der ersten Zeitzeile',as_image(rowpage,rh,1.8)),('Probespalte rechts von Freitag',as_image(colpage,cr,1.8))],width=800))
    for stem,file in [('Verbunden','zellen-verbinden'),('Geteilt','zellen-teilen')]:
        with fitz.open(render/('Stundenplan_'+stem+'.pdf')) as d:
            page=d[0]
            last=find(page,'Hinweis')
            first=find(page,'14.15–15.45')
            bounds=inset_union(first,last,x0=24,x1=page.rect.width-24,expand=31)
            save(file,as_image(page,bounds,1.35))
    page=start[0]
    title=as_image(page,inset_union(find(page,'Arbeitsblatt · Meine Word-Hilfe'),x0=61,x1=535,expand=8),2)
    chk=inset_union(find(page,CHECKS[0]),find(page,CHECKS[1]),x0=61,x1=535,expand=8)
    img=as_image(page,chk,2)
    for rect in page.search_for('Arbeitsblatt'):
        if rect.intersects(chk):
            ImageDraw.Draw(img).line(((rect.x0-chk.x0)*2,(rect.y1-chk.y0)*2+3,(rect.x1-chk.x0)*2,(rect.y1-chk.y0)*2+3),fill='#12645E',width=3)
    save('suchtreffer',card([('Ein Treffer im Titel',title),('Zwei Treffer im Text',img)],width=1010))
    for which,d in [('vorher',v1),('nachher',v2)]:
        page=d[0]
        needle='Diese Zeile' if which=='vorher' else 'Meine neue Fassung.'
        crop=inset_union(find(page,needle),x0=63,x1=364,expand=9)
        if which=='vorher': old=as_image(page,crop,2.5)
        else: new=as_image(page,crop,2.5)
    save('versionstest',card([('Version 1',old),('Version 2',new)],width=810))
    for d in (word,start,p1,before_expansion,p3,hours,raster,v1,v2):
        d.close()

def run(out, scratch):
    out.mkdir(parents=True, exist_ok=True)
    scratch.mkdir(parents=True, exist_ok=True)
    docs = {
        'Wordhilfe_Start': wordhelp(), 'Stundenplan_Start': timetable(),
        'Layout_Start': layout(), 'Versionstest_Start': version(), 'Versionstest_Stand2': version(True),
        'Wordhilfe_VorErweiterung': wordhelp('before_expansion'),
        'Wordhilfe_P1': wordhelp('p1'), 'Wordhilfe_P3': wordhelp('p3'), 'Wordhilfe_Muster': wordhelp('final'),
        'Wordhilfe_Tippzeile': wordhelp('tiprow'),
        'Stundenplan_Muster': timetable('final'),'Stundenplan_Raster': timetable('raster'),
        'Stundenplan_Zeile': timetable('row'), 'Stundenplan_Spalte': timetable('col'),
        'Stundenplan_Verbunden': timetable('join'), 'Stundenplan_Geteilt': timetable('split'),
        'Layout_A4_Quer':layout(landscape=True), 'Layout_A3_Quer':layout('A3',True),
    }
    for stem,doc in docs.items():
        target=scratch/(stem+'.docx')
        doc.save(target)
        if stem.endswith(('_Start','_Stand2')):
            shutil.copyfile(target, out/target.name)
    profile=scratch/'lo-profile'
    fonts = subprocess.run(['fc-list', ':', 'family'],capture_output=True,text=True).stdout.lower()
    if 'aptos' not in fonts:
        # On Linux, use the bundled sans-serif face for legible exports.
        # The actual Word documents retain their explicit Aptos font settings.
        user = profile/'user'
        user.mkdir(parents=True,exist_ok=True)
        substitute = 'Carlito' if 'carlito' in fonts else 'Liberation Sans'
        (user/'registrymodifications.xcu').write_text(f'''<?xml version="1.0" encoding="UTF-8"?>
<oor:items xmlns:oor="http://openoffice.org/2001/registry">
<item oor:path="/org.openoffice.Office.Common/Font/Substitution"><prop oor:name="Replacement" oor:op="fuse"><value>true</value></prop></item>
<item oor:path="/org.openoffice.Office.Common/Font/Substitution/FontPairs"><node oor:name="_0" oor:op="replace">
<prop oor:name="ReplaceFont" oor:op="fuse"><value>Aptos</value></prop>
<prop oor:name="SubstituteFont" oor:op="fuse"><value>{substitute}</value></prop>
<prop oor:name="Always" oor:op="fuse"><value>true</value></prop>
<prop oor:name="OnScreenOnly" oor:op="fuse"><value>false</value></prop>
</node></item></oor:items>''', encoding='utf-8')
    cmd=['soffice','-env:UserInstallation='+ profile.resolve().as_uri(),'--headless','--convert-to','pdf','--outdir',str(scratch)]
    subprocess.run([*cmd, *(str(scratch/(stem+'.docx')) for stem in docs)],check=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    for stem in ('Wordhilfe_Muster','Stundenplan_Muster','Layout_A4_Quer','Layout_A3_Quer'):
        shutil.copyfile(scratch/(stem+'.pdf'), out/(stem+'.pdf'))
    illustrate(scratch,out)

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--scratch',type=Path)
    args=parser.parse_args()
    with tempfile.TemporaryDirectory(prefix='week50-word-') as temp:
        run(args.out.resolve(),(args.scratch or Path(temp)).resolve())
