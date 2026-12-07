"""Generate the original, accessible illustrations used alongside the Word instructions."""
from pathlib import Path
from xml.sax.saxutils import escape, quoteattr
from PIL import ImageFont

OUT = Path(__file__).resolve().parents[2] / 'dist' / 'assets' / 'week50' / 'material'
WIDTH = 560
PAPER, BG = '#ffffff', '#f1f6f3'
INK, QUIET = '#163832', '#435c55'
TEAL, PALE, BORDER = '#075d52', '#d9eee5', '#c3d4cc'
BLUE, SELECT = '#205695', '#cde2ff'
ORANGE, GOLD = '#a34410', '#faead4'
GRAY = '#82968b'
FAMILY = 'Arial, Helvetica, sans-serif'
FONTS = Path('/usr/share/fonts/truetype/liberation2')

def length(s, sz, bold=False):
    name = 'LiberationSans-Bold.ttf' if bold else 'LiberationSans-Regular.ttf'
    return ImageFont.truetype(str(FONTS / name), sz).getlength(s)

def wrap(text, limit, size, bold=False):
    lines = ['']
    for word in text.split():
        proposed = (lines[-1] + ' ' + word).strip()
        if length(proposed, size, bold) <= limit:
            lines[-1] = proposed
        else:
            lines.append(word)
    return lines

def att(**props):
    return ' '.join(f'{k.replace("_","-")}={quoteattr(str(v))}' for k,v in props.items() if v is not None)

class Image:
    def __init__(self, slug, height, title, desc):
        self.slug,self.height,self.title,self.desc=slug,height,title,desc
        self.parts=[]
        self.rect(0,0,WIDTH,height,BG,0)
    def rect(self,x,y,w,h,fill=PAPER,r=0,stroke=None,sw=None,**kwargs):
        self.parts.append('<rect '+att(x=x,y=y,width=w,height=h,fill=fill,rx=r,stroke=stroke,stroke_width=sw,**kwargs)+'/>')
    def line(self,x1,y1,x2,y2,color=BORDER,w=1,**kwargs):
        self.parts.append('<line '+att(x1=x1,y1=y1,x2=x2,y2=y2,stroke=color,stroke_width=w,**kwargs)+'/>')
    def text(self,x,y,s,size=23,colour=INK,bold=False,anchor=None,family=None,**kwargs):
        style=att(x=x,y=y,fill=colour,font_size=size,font_weight=700 if bold else None,text_anchor=anchor,font_family=family,**kwargs)
        self.parts.append('<text '+style+'>'+escape(s)+'</text>')
    def mixed(self,x,y,segments,size=23):
        origin=x
        for s,color,weight in segments:
            self.text(x,y,s,size,color,weight)
            x+=length(s,size,weight)
        return x-origin
    def inset(self,y,h):
        self.rect(18,y,WIDTH-36,h,PAPER,12,BORDER,1.5)
    def heading(self,y,title):
        self.text(24,y,title,24,TEAL,True)
    def label(self,x,y,s):
        self.text(x,y,s,20,QUIET,True)
    def para(self,x,y,txt,sz=23,limit=465,spacing=29,mark=False):
        lines=wrap(txt,limit,sz)
        for i,ln in enumerate(lines):
            self.text(x,y,ln,sz)
            if i==len(lines)-1 and mark:
                self.text(x+length(ln,sz)+3,y,'¶',sz,BLUE,True)
            y+=spacing
        return y
    def pill(self,x,y,s,w=None,fill=PALE,colour=TEAL,fs=18):
        w=w or (length(s,fs,True)+24)
        self.rect(x,y,w,30,fill,6)
        self.text(x+w/2,y+21,s,fs,colour,True,'middle')
        return w
    def save(self):
        svg=(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {self.height}" '
             f'width="{WIDTH}" height="{self.height}" role="img" aria-labelledby="title desc">'
             f'<title id="title">{escape(self.title)}</title><desc id="desc">{escape(self.desc)}</desc>'
             f'<g font-family="{FAMILY}">'+''.join(self.parts)+'</g></svg>\n')
        (OUT/('weg-'+self.slug+'.svg')).write_text(svg,encoding='utf-8')

def dotted(im,x,y,content,size=24):
    # Each symbol marks a real space. The vertical cursor takes no additional
    # document space; the diagram leaves a few pixels so its location is clear.
    for group in content:
        if group=='|':
            im.line(x+1,y-size+2,x+1,y+4,ORANGE,3)
            im.line(x-3,y-size+2,x+5,y-size+2,ORANGE,2)
            im.line(x-3,y+4,x+5,y+4,ORANGE,2)
            x+=5
        else:
            font = 'DejaVu Sans, Arial, sans-serif' if group in ('↵','¶') else None
            im.text(x,y,group,size,BLUE if group in ('·','···','↵','¶') else INK,False,family=font)
            x+=length(group,size) + (2 if group in ('···','↵') else 0)
    return x

def address():
    im=Image('adresse',426,'Nach dem dritten Punkt klicken',
             'Beim ersten Wechsel steht die Schreibmarke direkt nach drei Leerzeichen vor Lindenweg. Beim zweiten Wechsel steht sie nach drei Leerzeichen vor 3000. Nach Shift + Enter folgen zwei Zeilenwechsel und zum Schluss ein Absatzzeichen.')
    im.heading(35,'Nach dem dritten Punkt klicken')
    im.inset(49,145)
    im.text(34,80,'Vor dem L von «Lindenweg»',19,QUIET,True)
    dotted(im,34,110,['Mira','·','Beispiel','···','|','Lindenweg','·','8'])
    im.text(34,146,'Vor der 3 von «3000»',19,QUIET,True)
    dotted(im,34,177,['Lindenweg','·','8','···','|','3000','·','Bern'])
    im.heading(238,'Nach beiden Zeilenwechseln')
    im.inset(253,155)
    for i,segments in enumerate([['Mira','·','Beispiel','···','↵'],['Lindenweg','·','8','···','↵'],['3000','·','Bern','¶']]):
        dotted(im,37,290+37*i,segments)
    im.save()

def address_transfer():
    im=Image('zeilenprobe',367,'So sieht der zweite Adressblock aus',
             'Lina Muster, Rainweg 4 und 3400 Burgdorf stehen auf drei Zeilen im selben Absatz. In der Kontrollansicht steht an den ersten zwei Zeilenenden je ein geknickter Pfeil, am Ende ein Absatzzeichen.')
    im.heading(35,'Adresse auf dem Blatt')
    im.inset(48,120)
    for i,line in enumerate(['Lina Muster','Rainweg 4','3400 Burgdorf']): im.text(37,79+34*i,line,25)
    im.heading(211,'Kontrolle mit ¶')
    im.inset(225,125)
    for i,parts in enumerate([['Lina','·','Muster','↵'],['Rainweg','·','4','↵'],['3400','·','Burgdorf','¶']]):
        dotted(im,37,258+34*i,parts,25)
    im.save()

def paragraphs():
    first='Letzte Woche haben wir in der Schule den Umgang mit Word geübt. Ich kann jetzt einen Text übersichtlich gestalten.'
    second='Besonders praktisch finde ich die Arbeit mit Tabellen. Damit kann ich meinen Stundenplan selbst anpassen.'
    im=Image('absatz',426,'Zwei Gedanken als zwei Absätze',first+' Neuer Absatz. '+second)
    im.heading(35,'Zwei Gedanken, zwei Absätze')
    im.inset(48,358)
    im.rect(35,67,5,143,TEAL,2)
    im.text(52,93,'Einleitung',20,TEAL,True)
    im.para(52,127,first,23,445,30,True)
    im.rect(35,227,5,158,'#bb783e',2)
    im.text(52,254,'Hauptteil',20,ORANGE,True)
    im.para(52,287,second,23,445,30,True)
    im.save()

def page_marks(im,x,y):
    im.line(x,y,x+107,y,'#72867e',3,stroke_linecap='round')
    im.line(x,y+12,x+71,y+12,'#b1c0b8',3,stroke_linecap='round')

def compare_page(im,top,after):
    im.label(24,top,'Nach der Ergänzung auf Seite 1' if after else 'Vor der Ergänzung')
    y=top+13
    for x,label in [(28,'Seite 1'),(287,'Seite 2')]:
        im.rect(x,y,239,126,'#fff',3,BORDER,1.5)
        im.text(x+13,y+25,label,17,QUIET,True)
    page_marks(im,43,y+42)
    if after:
        im.rect(41,y+66,210,43,PALE,4)
        im.text(48,y+84,'Ein Absatz kommt',18,TEAL,True)
        im.text(48,y+103,'hinzu.',18,TEAL,True)
    im.text(299,y+55,'Meine Word-Befehle',21,TEAL,True)
    page_marks(im,302,y+76)

def pagebreak():
    im=Image('umbruch',420,'Was der Seitenumbruch bewirkt',
             'Vor und nach einem zusätzlichen Absatz auf Seite 1 steht die Überschrift Meine Word-Befehle an derselben Stelle, oben auf Seite 2. Das gilt, solange der Text auf Seite 1 Platz hat.')
    im.heading(35,'Den Seitenanfang vergleichen')
    compare_page(im,72,False);compare_page(im,238,True)
    im.save()

def paper():
    im=Image('papier',530,'Ausrichtung und Papiergrösse',
             'Die Blätter sind im gleichen Massstab gezeichnet. Oben wird ein A4-Blatt quer gedreht. Unten wächst ein quer liegendes A4-Blatt auf A3. Ein A3-Blatt ist so gross wie zwei A4-Blätter.')
    im.heading(35,'Ausrichtung ändern')
    # All six dimensions use the same scale; ISO A sizes in centimetres.
    scale=5.75
    def sheet(x,y,w,h,label,split=False):
        w*=scale;h*=scale
        im.rect(x,y,w,h,PAPER,2,'#759287',1.6)
        im.line(x+12,y+18,x+w*.6,y+18,GRAY,2)
        im.line(x+12,y+28,x+w*.43,y+28,'#bbcac1',2)
        if split: im.line(x+w/2,y+2,x+w/2,y+h-2,'#b7c6be',1.4,stroke_dasharray='4 4')
        im.text(x+w/2,y+h+23,label,19,INK,True,'middle')
    sheet(55,52,21,29.7,'A4 hoch')
    sheet(307,52+(29.7-21)*scale,29.7,21,'A4 quer')
    im.text(238,161,'→',27,TEAL,True,'middle')
    im.line(24,258,536,258)
    im.heading(291,'Papiergrösse ändern')
    sheet(26,310+(29.7-21)*scale,29.7,21,'A4 quer')
    sheet(289,310,42,29.7,'A3 quer',True)
    im.text(242,421,'→',27,TEAL,True,'middle')
    im.save()

def headers():
    im=Image('kopf',356,'Einmal schreiben, auf beiden Seiten lesen',
             'Der obere Seitenrand beider Seiten zeigt dieselbe Kopfzeile Medien und Informatik · Word-Werkstatt. Der Haupttext beginnt darunter. Auf Seite 1 beginnt die Word-Hilfe, auf Seite 2 stehen Meine Word-Befehle.')
    im.heading(35,'Die Kopfzeile auf beiden Seiten')
    for i,(y,body) in enumerate([(52,'Arbeitsblatt · Meine Word-Hilfe'),(204,'Meine Word-Befehle')],1):
        im.inset(y,130);im.text(35,y+26,'Seite '+str(i),18,QUIET,True)
        im.rect(34,y+36,492,38,PALE,3)
        im.text(43,y+62,'Medien und Informatik · Word-Werkstatt',22,TEAL,True)
        im.line(36,y+84,524,y+84,BORDER,1,stroke_dasharray='5 4')
        im.text(43,y+114,body,22)
    im.save()

def footers():
    im=Image('fuss',373,'Die gesamte Fusszeile einschliesslich der Zahl markieren',
             'Die Auswahl reicht vom ersten Buchstaben in Mira bis zur Ziffer 1. Name, Wort Seite und automatische Zahl haben dieselbe Schriftgrösse. Unten auf Seite 2 steht Mira Beispiel · Seite 2.')
    im.heading(35,'Vom ersten Buchstaben bis zur Zahl')
    im.inset(51,116)
    row='Mira Beispiel · Seite 1';size=27
    im.rect(36,70,length(row,size)+10,39,SELECT,1)
    im.text(40,98,row,size)
    im.text(38,143,'Schrift für die ganze Auswahl',19,QUIET)
    im.pill(324,120,'Aptos  9')
    im.heading(208,'Am unteren Seitenrand')
    for i,y in enumerate([224,285],1):
        im.inset(y,52)
        im.text(33,y+32,'Seite '+str(i),18,QUIET,True)
        im.line(110,y+10,110,y+40)
        im.text(126,y+34,'Mira Beispiel · Seite '+str(i),23)
    im.save()

def fields():
    im=Image('feld',296,'Die neue Seite zählt automatisch weiter',
             'Beim Einfügen einer dritten Seite steht in der Fusszeile automatisch Seite 3. Die Fusszeilen davor zeigen 1 und 2.')
    im.heading(35,'Beim Einfügen einer dritten Seite')
    for i,y in enumerate([54,131,208],1):
        im.inset(y,62);im.pill(34,y+15,'Seite '+str(i),100,PALE if i==3 else '#e7eeea')
        im.text(155,y+40,'Mira Beispiel · Seite '+str(i),24,INK)
    im.save()

def table_snippet(im,y,front):
    x=26;w=508;edge=x+w;split=365
    h=56+(56 if front else 0)
    im.rect(x,y,w,h,'#fff',2,BORDER,1.6)
    if front:im.rect(x+1,y+57,w-2,54,'#edf7f2')
    im.line(split,y,split,y+h,BORDER,1.6)
    im.text(x+12,y+34,'Auf einer neuen Seite beginnen',21)
    im.text(split+12,y+34,'Ctrl + Enter',21)
    if front:
        im.line(x,y+56,edge,y+56,BORDER,1.6)
        im.line(x+14,y+70,x+14,y+99,ORANGE,2)
def tablerow():
    im=Image('zeile',326,'Eine zusätzliche Zeile unter der letzten Befehlszeile',
             'Am Anfang endet die Tabelle mit Auf einer neuen Seite beginnen und Ctrl + Enter. Nach Darunter einfügen folgt eine ganze leere Zeile mit zwei Zellen. Die Schreibmarke steht unten links.')
    im.heading(35,'Vorher · letzte Zeile der Tabelle')
    table_snippet(im,51,False)
    im.heading(155,'Nach «Darunter einfügen»')
    table_snippet(im,172,True)
    im.text(28,311,'Unten sind zwei leere Zellen entstanden.',20,TEAL,True)
    im.save()

def paste():
    im=Image('einfuegen',340,'Der Tipp übernimmt die Schrift der Tabelle',
             'Auf der Webseite ist der Tipp violett und gross. In der rechten Spalte der Tabelle erscheint derselbe Satz nach Nur den Text übernehmen im gleichen Schriftbild wie Ctrl + Enter darüber.')
    im.heading(35,'Auf der Webseite')
    im.inset(51,62)
    im.text(35,91,'Klicken Sie unter «Start» auf ¶.',28,'#84345f',True,family='Georgia, DejaVu Serif, serif')
    im.heading(159,'In Ihrer Befehlstabelle')
    im.inset(177,142)
    im.rect(35,191,491,38,TEAL,4)
    im.text(47,216,'So geht es in Word',22,'#fff',True)
    im.text(47,260,'Ctrl + Enter',23)
    im.line(36,273,525,273)
    im.text(47,305,'Klicken Sie unter «Start» auf ¶.',23)
    im.save()

def search():
    im=Image('finden',390,'Raumänderung für Donnerstag',
             'Die drei kommenden Lektionen am Donnerstag wechseln von Raum 203 nach Raum 105. Im historischen Satz über letzten Donnerstag bleibt Raum 203 stehen.')
    im.heading(35,'Drei Lektionen wechseln den Raum')
    im.inset(50,207)
    im.text(36,84,'Donnerstag',21,TEAL,True)
    im.text(307,84,'Bisher',19,QUIET,True)
    im.text(437,84,'Neu',19,TEAL,True)
    for n,(time,subject) in enumerate([('08.30','Deutsch'),('09.30','Mathematik'),('10.30','Englisch')]):
        y=103+48*n;im.line(35,y,524,y)
        im.text(36,y+31,time,21,INK,True)
        im.text(110,y+31,subject,21)
        im.text(289,y+31,'Raum 203',20,QUIET)
        im.text(397,y+31,'→',21,TEAL,True)
        im.text(431,y+31,'Raum 105',20,TEAL,True)
    im.heading(298,'Ein Treffer bleibt stehen')
    im.inset(311,62);im.pill(32,328,'Rückblick',114,GOLD,ORANGE)
    im.text(160,350,'Letzten Donnerstag',20,INK)
    im.text(376,350,'Raum 203',20,ORANGE,True)
    im.save()

def replace_all():
    im=Image('alle',356,'Ein neuer Treffpunkt für alle drei Termine',
             'Treffpunkt: Empfang wird überall durch Treffpunkt: Bibliothek ersetzt. Um 08.15, 10.15 und 13.15 Uhr steht derselbe neue Treffpunkt.')
    im.heading(35,'Alle drei Treffpunkte ändern')
    im.inset(51,104)
    im.text(36,88,'Suchen',19,QUIET,True); im.text(160,88,'Treffpunkt: Empfang',23)
    im.line(35,103,526,103)
    im.text(36,137,'Ersetzen',19,TEAL,True);im.text(160,137,'Treffpunkt: Bibliothek',23,TEAL,True)
    im.heading(195,'So steht es im Raumplan')
    im.inset(209,131)
    for i,time in enumerate(['08.15','10.15','13.15']):
        y=239+i*40
        im.text(36,y,time+' Uhr',21,QUIET,True)
        im.text(163,y,'Treffpunkt: Bibliothek',22)
        if i<2: im.line(35,y+13,525,y+13)
    im.save()

def main():
    OUT.mkdir(parents=True,exist_ok=True)
    for build in (address,address_transfer,paragraphs,pagebreak,paper,headers,footers,fields,tablerow,paste,search,replace_all):
        build()

if __name__=='__main__':
    main()
