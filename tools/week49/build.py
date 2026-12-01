"""Build the navigable week 49 workbook from its teaching material and templates."""
import html
import json
from pathlib import Path

from folder import render_folder
from guides import action_guides, render_submission
from choices import render_optional, render_topics
from workcards import render_step

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / 'tools/week49'
OUT = ROOT / 'dist'
ASSETS = 'assets/week49/'
MATERIAL = ASSETS + 'materials/'
E = html.escape


def read_json(path):
    return json.loads(path.read_text(encoding='utf-8'))


def video(clip):
    title = E(clip['label'])
    return f'''<div class="video49"><strong>{title}</strong><p class="small49">{E(clip['source'])}</p>
    <div class="actions49"><button type="button" class="button49 light" data-video="{clip['id']}" data-title="{title}" data-start="{clip['start']}" data-end="{clip['end']}" aria-expanded="false">Videoausschnitt ansehen</button>
    <a href="https://www.youtube.com/watch?v={clip['id']}&amp;t={clip['start']}s" target="_blank" rel="noopener noreferrer">Auf YouTube öffnen</a></div><div data-video-slot></div>
    <small>Beim Abspielen wird YouTube geladen. Hier endet der Ausschnitt automatisch.</small></div>'''


def nav_steps():
    labels = ['Dateien hochladen', 'Schrift gestalten', 'Absätze und Liste', 'Überschriften setzen', 'Bild einfügen', 'Zwei Bilder vergleichen', 'Datei prüfen']
    links = ''.join(f'<a href="#P{i}" data-step-link="P{i}"><span class="step-code49">P{i}</span>{label}<span class="done-mark49" aria-hidden="true">✓</span></a>' for i, label in enumerate(labels, 1))
    options = ''.join(f'<option value="P{i}">P{i} · {label}</option>' for i, label in enumerate(labels, 1))
    return f'<nav class="step-nav49" aria-label="Sieben Pflichtschritte">{links}</nav><label class="step-picker49">Schritt wechseln<select id="step-picker49">{options}</select></label>'


def final_checks():
    rows = [
        ('datei', 'Datei', 'Eine A4-Seite als DOCX mit meinem Namen. Sie liegt im Schul-OneDrive unter Informatik › Textverarbeitung › Woche 49.', 'P1'),
        ('schrift', 'Schrift', 'Fliesstext in Aptos 11. Zwei wichtige Stellen sind fett.', 'P2'),
        ('absatz', 'Absätze', 'Zeilenabstand 1,5. Gleichmässige Abstände und eine echte Liste.', 'P3'),
        ('titel', 'Gliederung', 'Ein «Titel» und zwei Zwischenüberschriften mit «Überschrift».', 'P4'),
        ('bild', 'Bild', 'Das Bild behält seine Form. Der Text fliesst daneben. Die Bildquelle ist angegeben.', 'P6'),
        ('test', 'Änderungstest', 'Das Bild ist beim Einfügen eines Absatzes mitgewandert. Die gespeicherte Datei lässt sich wieder öffnen.', 'P7'),
    ]
    return ''.join(f'<div><label><input type="checkbox" data-final-check data-check="final-{key}"><span><b>{label}</b>{value}</span></label><a href="#{step}" aria-label="{label} in {step} nachschauen">{step} ansehen</a></div>' for key, label, value, step in rows)


def render():
    data = read_json(OUT / MATERIAL / 'topics.json')
    topics = data['topics'] + [dict(data['ownTopic'], description='Arbeiten Sie mit Ihrem eigenen Text und Bild.')]
    media = read_json(SOURCE / 'media-sources.json')
    media['photos'].sort(key=lambda photo: (photo['topic'], photo['topic'] == 'C' and photo['id'] != 'gemuese-wrap'))
    credits = ''.join(f'<li><a href="{E(p["sourceUrl"])}">{E(p["title"])}</a> · {E(p["author"])} · <a href="{E(p["licenseUrl"])}">{E(p["license"])}</a></li>' for p in media['photos'])
    guides = action_guides(topics, media)
    inserts = {
        'SUBMISSION': render_submission(),
        'FOLDER': render_folder(),
        'TOPICS': render_topics(topics, media),
        'STEPS': ''.join(render_step(step, video, guides) for step in read_json(SOURCE / 'steps.json')),
        'OPTIONAL': render_optional(read_json(SOURCE / 'optional.json')),
        'STEP_NAV': nav_steps(),
        'FINAL_CHECKS': final_checks(),
        'CREDITS': credits,
    }
    page = (SOURCE / 'lesson.template.html').read_text(encoding='utf-8')
    for key, value in inserts.items():
        page = page.replace('{{' + key + '}}', value)
    page = '\n'.join(line.rstrip() for line in page.splitlines()) + '\n'
    (OUT / 'woche49.html').write_text(page, encoding='utf-8')


if __name__ == '__main__':
    render()
