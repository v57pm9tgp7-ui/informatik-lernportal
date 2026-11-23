"""Build the KW48 discovery gallery and illustrative SVG previews. No external assets."""
from pathlib import Path
import json, html, math
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'dist'; ASSETS=OUT/'assets/week48'
DATA=json.loads((Path(__file__).parent/'discoveries.json').read_text())
E=html.escape
COLORS={'Gestalten':('#e2f1ed','#18675f'),'Knobeln':('#eee9f8','#644695'),'Entdecken':('#e3eef8','#245b84'),'Klang':('#f8eae0','#96502d')}
def svg(body,bg='#e3f0ed'):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 360"><rect width="640" height="360" fill="{bg}"/>{body}</svg>'
def circle(x,y,r,fill): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}"/>'
def rect(x,y,w,h,fill,rx=8): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"/>'
def text(x,y,t,size=24,fill='#173849',weight=600): return f'<text x="{x}" y="{y}" font-family="Arial,sans-serif" font-size="{size}" font-weight="{weight}" fill="{fill}">{E(t)}</text>'
def path(d,stroke='#245960',width=5,fill='none'): return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>'
def art(kind):
    s=''; bg='#e2efec'
    if kind=='town':
        bg='#def0f1'; s=path('M0 305 Q160 280 320 309 T640 305','#98c7ce',4)
        for x,y,h,c in [(95,135,125,'#efb171'),(183,100,160,'#7aaca0'),(271,160,100,'#ba91bd'),(359,75,185,'#78a0b8'),(447,125,135,'#df907b')]:
            s+=rect(x,y,76,h,c,3)+path(f'M{x-5} {y} L{x+38} {y-35} L{x+81} {y}',c,5,c)
            for yy in range(y+22,y+h-15,38):s+=rect(x+16,yy,13,21,'#fff8ec',2)+rect(x+47,yy,13,21,'#fff8ec',2)
        s+=rect(66,260,505,28,'#a3bcb6',4)
    elif kind=='silk':
        bg='#152a3f'
        for i in range(12):
            d=i*10
            s+=path(f'M320 50 C{110+d} {80+d} {80+d} {270-d} 320 310 C{560-d} {270-d} {530-d} {80+d} 320 50', ['#71d5c3','#a88fe7','#d5f2b5'][i%3],1.8)
    elif kind in ('draw','quickdraw','logos'):
        bg='#f1ede0' if kind=='draw' else '#e9eff9'
        s=rect(55,55,530,248,'#fff',15)
        if kind=='draw':s+=path('M110 236 L135 140 L180 143 L200 240 M120 199 L192 199','#a1b1b6',4)+path('M269 180h70 m-15 -15 15 15-15 15','#416877',4)+path('M407 250V138h83v112 M418 138v-25h60v25 M422 177h53 M422 211h53','#146d64',6)
        elif kind=='quickdraw':s+=path('M200 235 L240 165 L325 235 H200 L275 128 M240 165 H315 L345 235 M275 128h37','#2c667a',5)+f'<g fill="none" stroke="#2c667a" stroke-width="5"><circle cx="200" cy="235" r="40"/><circle cx="345" cy="235" r="40"/></g>'+text(420,132,'20 s',28,'#8c4c93')
        else:s+=path('M120 225L150 120L180 225L210 120L240 225','#bf7336',8)+path('M352 150L395 230L450 132L507 230','#8160a5',8)+text(130,280,'Aus dem Gedächtnis',21)
    elif kind=='avatar':
        bg='#e9e5f3';s=circle(320,172,126,'#c1b7d9')+path('M217 301Q230 226 320 226Q410 226 423 301','#3a6984',1,'#3a6984')+rect(299,207,43,45,'#bc8060',12)+circle(320,157,67,'#dca681')+path('M252 158Q235 78 308 80Q389 67 388 151L350 120L282 130','#213c4b',1,'#213c4b')+circle(298,165,5,'#213c4b')+circle(345,165,5,'#213c4b')+path('M299 196Q320 212 342 196','#935648',4)
    elif kind=='phone':
        bg='#e7ecf6';s=rect(224,35,190,290,'#183b50',25)+rect(234,45,170,270,'#bba2d8',17)
        for x,y in [(267,85),(327,85),(267,146)]:s+=circle(x,y,26,'#263b53')+circle(x,y,13,'#77aeb5')+circle(x-4,y-5,4,'#e9f5fc')
        s+=circle(322,243,28,'#e5d3ed')+rect(78,98,75,75,'#fff',16)+circle(115,135,25,'#528a94')+rect(470,195,95,70,'#fff',12)+path('M487 228H547M517 206v44','#56778e',5)
    elif kind=='fluid':
        bg='#17324b'
        for i in range(9):s+=path(f'M-30 {90+i*18} Q150 {320-i*18} 300 {155+i*10} T670 {150+i*12}',['#55b8bd','#8f8fe0','#ce80c9'][i%3],12)
    elif kind=='pottery':
        bg='#f5e6dc';s=path('M259 65h122l-15 67q0 24 43 64q40 66-8 97H239q-48-31-8-97q43-40 43-64z','#9b5d3b',3,'#ce9166')+path('M246 203h148M233 233h174M245 263h150','#f3d4a5',10)+rect(170,304,300,14,'#9dafa9',7)
    elif kind=='alchemy':
        bg='#eae6f6';s=rect(55,130,175,100,'#fff',16)+rect(410,130,175,100,'#fff',16)+circle(320,180,42,'#b6a2d1')+text(303,194,'+',45,'#fff')+text(93,192,'Wasser',27)+text(449,192,'Erde',27)+circle(99,101,15,'#71a8c7')+circle(491,262,14,'#96af7c')
    elif kind=='rider':
        bg='#edf2f8';s=path('M34 115Q129 210 223 230T382 188Q440 152 490 205T620 238','#3e6981',7)+circle(206,153,14,'#c26e47')+path('M207 170l-15 32h43m-31-14 35 22M181 214h74','#435d75',7)
    elif kind=='photo':
        bg='#e9e6f2';s=rect(65,45,360,264,'#fff',12)+rect(80,60,330,200,'#c0cdd3',4)+path('M90 242l80-85 76 70 61-101 94 116','#6c8695',1,'#6c8695')+circle(352,102,25,'#f8e1aa')+text(106,291,'Wo?                Wann?',21)+circle(491,169,52,'#7755a4')+text(476,187,'?',52,'white')
    elif kind=='puzzle':
        bg='#ede8f4'
        for i in range(3):
            for j in range(3):s+=rect(177+i*95,45+j*90,88,83,['#557c9b','#c5a77f','#82aa9d'][(i+j)%3],7)
        s+=circle(267,86,13,'#557c9b')+circle(363,177,13,'#c5a77f')+circle(220,131,13,'#82aa9d')
    elif kind in ('space','elevator'):
        bg='#172f49';s=''.join(circle(x,y,r,'#e5f0f9') for x,y,r in [(70,60,2),(510,45,3),(130,280,3),(570,290,2),(420,90,2),(60,190,2)])
        if kind=='space':s+=circle(320,178,80,'#d6b98a')+f'<ellipse cx="320" cy="178" rx="168" ry="45" fill="none" stroke="#a8c6cd" stroke-width="14" transform="rotate(-25 320 178)"/>'
        else:s+=path('M258 0v360M383 0v360','#62879c',5)+rect(240,97,160,145,'#dcecf1',13)+rect(258,113,124,112,'#327184',7)+path('M320 134v69m-20-50 20-20 20 20','#caebe3',5)+text(435,175,'100 km',25,'#dcecf1')
    elif kind=='globe':
        bg='#dfeef0';s=circle(320,178,132,'#b1d7d9')+f'<g stroke="#528b92" stroke-width="3" fill="none"><circle cx="320" cy="178" r="132"/><ellipse cx="320" cy="178" rx="70" ry="132"/><ellipse cx="320" cy="178" rx="132" ry="52"/><path d="M188 178h264M320 46v264"/></g>'
        for x,y in [(270,122),(383,157),(336,238),(231,197)]:s+=circle(x,y,10,'#216f61')+circle(x,y,4,'#d7f4ba')
    elif kind=='sea':
        bg='#173d56';s=path('M0 60Q80 30 160 60T320 60T480 60T640 60','#7ab8c6',4)
        for x,y,z in [(140,147,1),(390,225,1.3),(215,280,.7)]:s+=f'<g transform="translate({x} {y}) scale({z})">'+path('M0 0Q55-35 95 0Q55 35 0 0L-30-28V28Z','#81b6be',1,'#81b6be')+circle(72,-5,4,'#15344b')+'</g>'
    elif kind=='blob':
        bg='#eee8f7'
        for x,h,c in [(89,140,'#cba2d4'),(212,210,'#85b2ce'),(335,175,'#80bfae'),(458,115,'#daaa7d')]:
            s+=rect(x,305-h,95,h,c,42)+circle(x+34,327-h,4,'#1d3b4b')+circle(x+61,327-h,4,'#1d3b4b')+circle(x+47,350-h,10,'#26445a')
    elif kind=='type':
        bg='#f4e9df';s=rect(65,65,510,235,'#fff',16)+text(112,142,'h a l l o',43,'#6f4b83')+path('M115 220h400','#ccbdcd',2)
        for i,h in enumerate([24,48,36,63,29,40,18,51,33,22]):s+=rect(119+i*39,240-h,13,h,'#a889ba',5)
    elif kind=='rhythm':
        bg='#243853';s=circle(157,162,78,'#83c7b0')+rect(282,75,144,144,'#a996d0',7)+path('M470 270L565 123L610 270Z','#e5b076',1,'#e5b076')+text(126,178,'A',45)+text(333,163,'S',45)+text(544,238,'D',42)
    elif kind=='music':
        bg='#1d3b4e';s=text(45,54,'IHR SOUND',22,'#aee2d7')+text(45,101,'Beat + Bass + Ihre Idee',29,'#fff')
        for row in range(3):
            for col in range(12):s+=rect(45+col*45,143+row*49,33,32,('#8cd1b3' if (col+row*2)%3==0 else '#55758a'),5)
    elif kind=='finish':
        bg='#e0efe9';s=rect(155,45,330,270,'#fff',16)+text(190,98,'MEIN PROJEKT',24)
        for i,label in enumerate(['vollständig','geprüft','gespeichert']):s+=rect(191,129+i*54,28,28,'#d6eee2',5)+path(f'M197 {143+i*54}l6 6 11-14','#237660',4)+text(237,151+i*54,label,24)
    elif kind=='code':
        bg='#e7edf7';s=rect(85,60,220,65,'#517597',8)+text(107,100,'vorwärts',24,'white')+rect(85,140,220,65,'#79619f',8)+text(107,180,'wiederholen',24,'white')+rect(85,220,220,65,'#517597',8)+text(107,260,'rechts',24,'white')+path('M400 80v78h120v100h-80','#619f96',14)+circle(440,257,13,'#a97b46')
    elif kind=='detective':
        bg='#eee7f4';s=rect(100,65,310,240,'#fff',14)+path('M133 110h180M133 145h228M133 180h160','#a3b5bf',7)+circle(403,191,66,'#dbd0ea')+f'<circle cx="403" cy="191" r="54" fill="none" stroke="#6f528d" stroke-width="11"/>'+path('M445 240l65 65','#6f528d',15)+text(388,210,'?',50,'#6f528d')
    elif kind=='logic':
        bg='#e1eee9';s=''
        for x,y in [(135,90),(320,70),(490,130),(175,270),(400,270)]:s+=path(f'M320 180L{x} {y}','#92b8ad',6)+circle(x,y,24,'#70a798')
        s+=circle(320,180,45,'#1f645f')+text(304,194,'?',39,'#fff')
    return svg(s,bg)
for item in DATA:(ASSETS/(item['art']+'.svg')).write_text(art(item['art']))
for kind in ['music','finish','code','detective','logic']:(ASSETS/(kind+'.svg')).write_text(art(kind))
# A schematic overview, not a screenshot of EasyRave.
s=rect(35,28,570,60,'#234456',10)+text(57,66,'PLAY',20,'#dceee9')+text(185,66,'TEMPO',18,'#dceee9')+text(278,66,'122',24,'#bce3cd')+text(404,66,'SAVE',18,'#dceee9')+text(493,66,'EXPORT',18,'#dceee9')
for i,label in enumerate(['DRUMS 1','BASS','CHORDS']):
 y=111+i*73;s+=rect(35,y,570,58,'#fff',8)+text(54,y+36,label,21)+rect(310,y+11,139,36,'#e5efeb',5)+text(327,y+35,'PRESETS',18)+rect(475,y+11,42,36,'#173d4a',5)+text(488,y+35,'M',20,'white')+rect(529,y+11,42,36,'#e5ecf1',5)+text(543,y+35,'S',20)
(ASSETS/'controls.svg').write_text(svg(s,'#e5eff3'))
HEADER='''<!doctype html><html lang="de-CH"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="light"><title>20 Entdeckungen · Woche 48 · MedienInfoLab</title><meta name="description" content="20 Webseiten zum freien Entdecken: gestalten, knobeln, reisen und mit Klängen spielen. Einfach starten, frei wählen."><link rel="stylesheet" href="assets/portal.css?v=42"><link rel="stylesheet" href="assets/week48/lesson.css?v=1"><link rel="stylesheet" href="assets/student-access.css"><script>document.documentElement.classList.add('student-access-check')</script><script defer src="assets/student-access.js"></script><script src="assets/cloud-sync.js"></script><script defer src="assets/week48/lesson.js?v=1"></script></head><body class="kw48"><a class="skip-link" href="#main">Direkt zum Inhalt</a><header class="site-header"><div class="header-inner"><a class="site-brand" href="index.html"><span class="brand-mark" aria-hidden="true">IT</span><span class="brand-copy"><strong>Informatik</strong><span>Unterricht bei Herrn Marti · GS1</span></span></a><nav class="desktop-nav" aria-label="Hauptnavigation"><a class="nav-link" href="index.html">Start</a><a class="nav-link" href="index.html#wochen">Wochen</a><a class="nav-link" href="projekte.html">Projekte</a></nav><details class="mobile-nav"><summary>Menü</summary><div class="mobile-menu"><a href="index.html">Start</a><a href="index.html#wochen">Wochen</a><a href="projekte.html">Projekte</a></div></details></div></header>'''
body='''<main class="lesson48" id="main"><a class="back48" href="woche48.html#entdecken">Zur Woche 48</a><section class="hero48 compact explore-hero"><p class="eyebrow">Erste Lektion · Freie Entdeckungszeit</p><h1>Was macht Ihnen Freude?</h1><p class="lead">20 Webseiten zum Ausprobieren. Schauen Sie sich um, wechseln Sie oder bleiben Sie bei Ihrem Favoriten. Sie entscheiden.</p><div class="hero-tags"><span>Keine Abgabe</span><span>Kein Vorzeigen</span><span>Kein Folgeauftrag</span></div></section><div class="note48"><p><strong>So geht es:</strong> Lesen Sie bei einer Karte «So starten Sie» und öffnen Sie die Webseite. Sie öffnet sich in einem neuen Tab. Diese Übersicht bleibt als Hilfe offen. Bei Musik und Ton verwenden Sie Kopfhörer.</p></div><div class="filter48" data-discovery-filter hidden><div class="filter-head"><label for="discovery-search">Worauf haben Sie Lust?<input id="discovery-search" type="search" placeholder="Zum Beispiel: Stadt, Zeichnen, Weltall …" autocomplete="off"></label><p class="filter-count" id="discovery-count" role="status">20 Angebote</p></div><div class="filter-buttons" role="group" aria-label="Angebote nach Interesse filtern">'''
for cat in ['Alle','Gestalten','Knobeln','Entdecken','Klang']:body+=f'<button type="button" data-filter="{cat}" aria-pressed="{str(cat=="Alle").lower()}">{cat}</button>'
body+='</div></div><div class="empty48" id="discovery-empty" hidden><p>Hier gibt es gerade keinen Treffer. Versuchen Sie ein anderes Wort oder zeigen Sie wieder alle Angebote.</p><button class="btn48 light small" type="button" data-reset-filter>Alle 20 anzeigen</button></div><div class="discovery-grid" id="angebote">'
for d in DATA:
    body+=f'''<article class="discovery" id="{d['id']}" data-category="{d['category']}"><img src="assets/week48/{d['art']}.svg" alt="" width="640" height="360" loading="lazy"><div class="discovery-body"><p class="eyebrow">{E(d['category'])} · {E(d['name'])}</p><h2>{E(d['title'])}</h2><p class="intro48">{E(d['text'])}</p><p class="start48"><strong>So starten Sie</strong>{E(d['start'])}</p><a class="btn48" href="{E(d['url'])}" target="_blank" rel="noopener noreferrer" aria-label="{E(d['name'])} in neuem Tab öffnen">Webseite öffnen</a><p class="small">{E(d['note'])}</p><details class="help48"><summary>Hilfe &amp; Ideen</summary><div><p>{E(d['help'])}</p><p><strong>Wenn Sie mögen:</strong> {E(d['idea'])}</p></div></details></div></article>'''
body+='''</div><section class="section48" id="hilfe"><h2>Falls etwas nicht klappt</h2><details class="help48"><summary>Die Webseite lädt nicht oder bleibt leer.</summary><div><p>Warten Sie kurz und laden Sie den Tab einmal neu. Öffnen Sie den Link bei Bedarf in Edge oder Chrome. Wenn eine Seite im Schulnetz nicht funktioniert, wählen Sie ein anderes Angebot.</p></div></details><details class="help48"><summary>Ich verstehe die englischen Wörter nicht.</summary><div><p>Beginnen Sie mit dem deutschen Startsatz auf der Karte. Bei Textseiten können Sie im Browsermenü die Übersetzung auf Deutsch wählen. Einzelne Spiele lassen sich durch Klicken und Ausprobieren verstehen.</p></div></details><details class="help48"><summary>Kann ich mein Ergebnis behalten?</summary><div><p>Ja, wenn Sie möchten. Nutzen Sie eine Speicher- oder Downloadfunktion der Webseite. Für ein Bild können Sie unter Windows <kbd>Windows + Umschalt + S</kbd> drücken, einen Ausschnitt wählen und die Aufnahme speichern. Sie müssen nichts abgeben.</p></div></details><details class="help48"><summary>Eine Seite zeigt Werbung, einen Download oder ein Abo.</summary><div><p>Bleiben Sie beim Browserangebot. Sie brauchen für diese Lektion kein kostenpflichtiges Abo. Falls eine Funktion eine Anmeldung oder Zahlung verlangt, wählen Sie eine andere Funktion oder eine andere Karte.</p></div></details><details class="help48"><summary>Darf ich wechseln? Muss ich alles ausprobieren?</summary><div><p>Sie dürfen wechseln. Es reicht genauso, sich mit einer einzigen Webseite zu beschäftigen, die Ihnen Freude macht. Es gibt keine Liste zum Abarbeiten und keinen Bericht am Schluss.</p></div></details></section><div class="actions"><a class="btn48 light" href="woche48.html#projektabschluss">Zum Auftrag der zweiten Lektion</a><a class="btn48 light" href="easyrave48.html">Lieber Musik mit EasyRave</a></div><footer class="footer48"><img src="assets/week46/bff.png" alt="BFF Bern"><p>MedienInfoLab · Woche 48<br><span class="small">Die Vorschaubilder sind Illustrationen. Die Links führen zu den Originalangeboten.</span></p></footer></main></body></html>'''
(OUT/'entdecken48.html').write_text(HEADER+body)
print(f'Built discovery gallery with {len(DATA)} offers and SVG diagrams.')
