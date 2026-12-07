"""Draw the labelled table examples for P3 at a scale that works on a small screen."""
from html import escape
from pathlib import Path

OUTPUT = Path(__file__).resolve().parents[2] / 'dist/assets/week50/material'
INK = '#172f40'
SUBTLE = '#536c76'
LINE = '#92a8ae'
PAPER = '#ffffff'
HEAD = '#0e625f'
SELECT = '#205bb4'
HIGHLIGHT = '#dfebff'
WARM = '#ffedb7'
FILL = {'Deutsch': '#f8e1bb', 'Englisch': '#ddeade', 'Mathematik': '#d8e9f6',
        'Informatik': '#dde3f6', 'Sport': '#d7f0eb', 'Berufswahl': '#f3dde7',
        'Mittagspause': '#ecf1f0', 'frei': '#ffffff'}


def rect(x, y, w, h, fill=PAPER, stroke='none', sw=1, radius=0, dash=None):
    pattern = f' stroke-dasharray="{dash}"' if dash else ''
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{pattern}/>')


def line(x1, y1, x2, y2, colour=LINE, sw=1):
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" '
            f'stroke="{colour}" stroke-width="{sw}"/>')


def txt(x, y, value, size=18, bold=False, fill=INK, anchor='start'):
    return (f'<text x="{x}" y="{y}" font-family="Segoe UI, Arial, sans-serif" '
            f'font-size="{size}" font-weight="{700 if bold else 400}" '
            f'text-anchor="{anchor}" fill="{fill}">{escape(value)}</text>')


def draw(name, description, width, height, items):
    (OUTPUT / f'p3-{name}.svg').write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" role="img" '
        f'viewBox="0 0 {width} {height}" width="{width}" height="{height}">'
        f'<title>{escape(description)}</title>\n' + '\n'.join(items) + '\n</svg>\n',
        encoding='utf-8')


def table(x, y, widths, rows, *, rh=36, fills=None, emphasis=None, centered=None,
          selected=None, head=False, marker=None, size=17):
    fills, emphasis, centered = fills or {}, emphasis or set(), centered or set()
    items = []
    for r, row in enumerate(rows):
        left = x
        for c, width in enumerate(widths):
            val = row[c]
            selected_here = selected and selected[0] <= r <= selected[2] and selected[1] <= c <= selected[3]
            background = fills.get((r, c), HEAD if head and r == 0 else PAPER)
            if selected_here:
                background = HIGHLIGHT
            is_center = (r,c) in centered
            color = PAPER if background == HEAD else INK
            top = y + r*rh
            items.append(rect(left, top, width, rh, background, LINE))
            lines = val.split('\n')
            for n, piece in enumerate(lines):
                text_y = top + rh/2 + size*.35 + (n - (len(lines)-1)/2)*(size+3)
                items.append(txt(left+width/2 if is_center else left+9, text_y, piece,
                                 size, (head and r==0) or (r,c) in emphasis, color,
                                 'middle' if is_center else 'start'))
            if marker == (r, c):
                items.append(line(left+10, top+6, left+10, top+rh-6, SELECT, 2))
            left += width
    if selected:
        r1,c1,r2,c2 = selected
        items.append(rect(x+sum(widths[:c1])+1.5, y+r1*rh+1.5,
                          sum(widths[c1:c2+1])-3, (r2-r1+1)*rh-3,
                          'none', SELECT, 3))
    return items


def single_column(name, col, heading, *, colors=None, bold_header=False):
    items = [rect(0,0,320,43+32*len(col),'#f1f6f6'),
             txt(13,22,heading,15,True,HEAD)]
    fills = {(r,0):color for r,color in (colors or {}).items()}
    items += table(13,31,[294],[[v] for v in col],rh=32,fills=fills,
                   emphasis={(0,0)} if bold_header else set(),size=16)
    draw(name, heading,320,43+32*len(col),items)


def capture(name, desc, widths, rows, **kwargs):
    rh = kwargs.get('rh',36)
    w = sum(widths)+24
    h = 24 + rh*len(rows)
    items = [rect(0,0,w,h,'#f1f6f6')] + table(12,12,widths,rows,**kwargs)
    draw(name,desc,w,h,items)


def grid():
    width,height=400,218
    items=[rect(0,0,width,height,'#f1f6f6'),txt(19,28,'2 Spalten × 4 Zeilen',20,True)]
    for r in range(6):
        for c in range(8):
            fill='#d8e9ff' if r < 4 and c < 2 else PAPER
            items.append(rect(20+27*c,44+26*r,23,22,fill,LINE,1,2))
    items += [rect(18,42,55,102,'none',SELECT,3,3),
              rect(47,122,23,22,WARM,SELECT,3,2),
              line(70,134,252,153,SELECT,2),
              txt(259,150,'Hier klicken',16,True,SELECT),
              txt(259,174,'2. Spalte',15),txt(259,194,'4. Zeile',15)]
    draw('raster','Zwei blaue Spalten über vier Zeilen. Klicken Sie in das markierte achte Feld unten rechts.',width,height,items)


def commands():
    capture('befehl-leer','Vier leere Zeilen mit je zwei Zellen. Die Schreibmarke blinkt links oben.',
            [236,183],[['',''] for _ in range(4)],rh=32,marker=(0,0))
    capture('befehl-links','In der linken oberen Zelle steht Das möchte ich tun.',
            [236,183],[['Das möchte ich tun',''],['','']],rh=36)
    capture('tab-sprung','Die Schreibmarke ist mit Tab nach rechts gesprungen. Das rechte Feld ist noch leer.',
            [236,183],[['Das möchte ich tun',''],['','']],rh=36,marker=(0,1))
    capture('befehl-rechts','In der ersten Zeile stehen das Ziel und der passende Word-Befehl.',
            [236,183],[['Das möchte ich tun','So geht es in Word'],['','']],rh=36)
    rows=[['Das möchte ich tun','So geht es in Word'],['Einen neuen Absatz beginnen','Enter'],
          ['In demselben Absatz auf einer\nneuen Zeile weiterschreiben','Shift + Enter'],
          ['Auf einer neuen Seite beginnen','Ctrl + Enter']]
    capture('befehl-alle','Die drei Tastenbefehle mit ihrem Zweck in einer Tabelle mit vier Zeilen.',
            [285,178],rows,rh=50,head=True,size=16)


def weekly_grid():
    days=['Zeit','Montag','Dienstag','Mittwoch','Donnerstag','Freitag']
    widths=[63,78,84,86,96,75]
    capture('wochenraster','Sechs Spalten und sieben Zeilen. Unter den Wochentagen liegen sechs freie Zeitblöcke.',
            widths,[days]+[['']*6 for _ in range(6)],rh=26,size=14)
    capture('erste-zeiten','Die ersten beiden Zeitblöcke stehen direkt unter Zeit.',
            [146,121],[['Zeit','Montag'],['08.00–08.45',''],['08.50–09.35','']],size=17)
    items=[rect(0,0,420,154,'#f1f6f6'),txt(17,24,'Blatt im Querformat',17,True),
           rect(20,37,158,105,PAPER,LINE,1,2),rect(27,44,144,91,'none',SELECT,1.6,0,'5 4'),
           line(178,73,219,73,SELECT,2),txt(232,76,'Seitenrand',17,True,SELECT),
           txt(232,102,'«Schmal»',18),txt(232,126,'1,27 cm ringsum',15,False,SUBTLE)]
    draw('rand','Das A3-Blatt liegt quer. Die schmalen Seitenränder sind rundum 1,27 cm breit.',420,154,items)


def edit_grid():
    r0=[['Zeit','Montag'],['08.00–08.45',''],['08.50–09.35','']]
    capture('zeile-vorher','Der erste Zeitblock ist die Ausgangszelle.',
            [154,122],r0,selected=(1,0,1,0))
    r1=[r0[0],r0[1],['',''],r0[2]]
    capture('zeile-neu','Zwischen den bisherigen Zeiten ist eine ganze leere Zeile entstanden.',
            [154,122],r1,selected=(2,0,2,1))
    r1[2]=['Probe','']
    capture('zeile-probe','Das Wort Probe steht links in der neuen Zeile.',
            [154,122],r1,selected=(2,0,2,0))
    capture('zeile-entfernt','Nach dem Löschen folgen die zwei ursprünglichen Zeitblöcke wieder aufeinander.',
            [154,122],r0)
    c0=[['Donnerstag','Freitag'],['',''],['','']]
    capture('spalte-vorher','Der Ausschnitt endet rechts mit Freitag.',
            [136,115],c0,selected=(0,1,0,1))
    c1=[[*a,''] for a in c0]
    capture('spalte-neu','Rechts von Freitag ist eine ganze, noch leere Spalte entstanden.',
            [124,97,105],c1,selected=(0,2,2,2))
    c1[0][2]='Probe'
    capture('spalte-probe','Probe steht ganz oben in der zusätzlichen Spalte.',
            [124,97,105],c1,selected=(0,2,0,2))
    capture('spalte-entfernt','Nach dem Löschen steht Freitag wieder ganz rechts.',
            [136,115],c0)


def clock():
    times=['Zeit','08.00–08.45','08.50–09.35','09.55–11.30','11.30–12.30','12.30–14.00','14.15–15.45']
    rows=[[t,'Montag' if i==0 else ''] for i,t in enumerate(times)]
    capture('zeit-eintraege','Die Zeitspalte enthält sechs Zeitblöcke einschliesslich der Mittagspause.',
            [147,113],rows,rh=28,size=15)
    capture('zeit-auswahl','Markiert sind alle sieben Zellen der Zeitspalte. Montag liegt ausserhalb.',
            [147,113],rows,rh=28,size=15,selected=(0,0,6,0))
    capture('zeit-fett','Nach dem Fettstellen erscheinen alle Zeitwerte links kräftiger.',
            [147,113],rows,rh=28,size=15,emphasis={(i,0) for i in range(7)})
    days=[['Dienstag','Mittwoch'],['Mathematik','Englisch'],['Mathematik','Informatik'],['Sport','Informatik']]
    capture('mitte-auswahl','Im Ausschnitt ist Mittwoch als ganze Spalte gewählt.',
            [154,154],days,rh=30,size=15,selected=(0,1,3,1),centered={(i,1) for i in range(4)})


def school_day():
    mon=['Montag','Deutsch','Englisch','Mathematik','Mittagspause','Informatik','Sport']
    fri=['Freitag','Mathematik','Berufswahl','Englisch','Mittagspause','Deutsch','frei']
    single_column('montag',mon,'Beispiel für einen ganzen Schultag')
    single_column('freitag',fri,'Beispiel mit einem freien Block')
    single_column('tage-titel',fri,'Der Wochentag fällt sofort auf',bold_header=True)
    single_column('fach-farbe',fri,'Eine Fachzelle erhält eine Farbe',
                  colors={1:FILL['Mathematik']},bold_header=True)
    wed=['Mittwoch','Englisch','Informatik','Informatik','Mittagspause','Berufswahl','Mathematik']
    single_column('fach-wiederholen',wed,'Gleiches Fach, gleiche Farbe',
                  colors={2:FILL['Informatik'],3:FILL['Informatik']},bold_header=True)
    single_column('pause',fri,'Für die Pause ist Platz im Plan',
                  colors={i:FILL[x] for i,x in enumerate(fri) if i},bold_header=True)


if __name__ == '__main__':
    OUTPUT.mkdir(parents=True,exist_ok=True)
    for draw_set in [grid,commands,weekly_grid,edit_grid,clock,school_day]:
        draw_set()
