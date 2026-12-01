"""Render the P3 selections and P5 credit examples from the same files learners use."""
import json
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

import fitz
from PIL import Image
from docx import Document
from docx.shared import Pt

from materials import TOPICS, OUT, ROOT, build_topic, set_font

GUIDES = OUT.parent / "anleitung"
MEDIA = json.loads((Path(__file__).with_name("media-sources.json")).read_text())["photos"]
EXAMPLE_PHOTO = {"A":"smartphone-fotografieren", "B":"bern-aare", "C":"gemuese-wrap", "D":"zeichnen-bleistifte"}


def save_clip(page, box, name):
    pix = page.get_pixmap(matrix=fitz.Matrix(2.3, 2.3), clip=box, alpha=False)
    image = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
    image.save(GUIDES / name, "WEBP", quality=93, method=6)


def selected_lines(page, texts, context, code):
    lines = []
    for text in texts:
        group = page.search_for(text)
        if not group:
            raise ValueError(f"Missing list item {code}: {text}")
        lines.extend(group)
    for line in lines:
        page.draw_rect(line + (-1.8, -1.2, 1.8, 1.2), color=None, fill=(0.69, 0.89, 0.94), overlay=False)
    intro = page.search_for(context)
    top = min(r.y0 for r in intro) - 4 if intro else lines[0].y0 - 6
    clip = fitz.Rect(29, top, page.rect.width - 30, lines[-1].y1 + 8)
    save_clip(page, clip, f"liste-{code.lower()}.webp")


def make_guides():
    GUIDES.mkdir(exist_ok=True)
    with TemporaryDirectory(prefix="w49-themen-") as temp:
        tmp = Path(temp)
        lists = {}
        context = {}
        for source in sorted(OUT.glob("*_Start.docx")):
            code = source.name[0]
            doc = Document(source)
            normal = doc.styles["Normal"]
            set_font(normal)
            normal.paragraph_format.line_spacing = 1.5
            normal.paragraph_format.space_after = Pt(6)
            doc.save(tmp / f"liste-{code}.docx")
            if code == "E":
                context[code] = doc.paragraphs[6].text
                lists[code] = [p.text for p in doc.paragraphs if p.text.endswith("Punkt Ihrer Liste")]
            else:
                topic = next(t for t in TOPICS if t["id"] == code)
                lists[code] = [txt for kind, txt in topic["blocks"] if kind == "list"]
                first = next(i for i, (kind, _) in enumerate(topic["blocks"]) if kind == "list")
                context[code] = topic["blocks"][first - 1][1]
                picture = next(p for p in MEDIA if p["id"] == EXAMPLE_PHOTO[code])
                # Some Commons JPEGs lack the JFIF/EXIF marker expected by python-docx.
                compatible = tmp / (code + ".jpg")
                with Image.open(ROOT / "dist" / picture["file"]) as image:
                    image.convert("RGB").save(compatible, quality=90)
                model = build_topic(topic, True, compatible, picture)
                model.save(tmp / f"nachweis-{code}.docx")
        subprocess.run(["soffice", "-env:UserInstallation=" + (tmp/"profile").as_uri(), "--headless", "--convert-to", "pdf",
                        "--outdir", str(tmp), *map(str, sorted(tmp.glob("*.docx")))], check=True)
        for code, texts in lists.items():
            with fitz.open(tmp/f"liste-{code}.pdf") as model:
                page = next(pg for pg in model if pg.search_for(texts[0]))
                selected_lines(page, texts, context[code], code)
            if code == "E":
                continue
            with fitz.open(tmp/f"nachweis-{code}.pdf") as model:
                last = model[-1]
                credit = last.search_for("Bild:")[0]
                line = last.get_text("words", clip=fitz.Rect(0,credit.y0-2,last.rect.width,credit.y1+2))
                right = max(w[2] for w in line)
                last.draw_rect(fitz.Rect(credit.x0-3,credit.y0-2,right+3,credit.y1+2),color=None,fill=(0.78,0.93,0.83),overlay=False)
                # Crop on whole lines of the final paragraph, with the credit immediately below.
                body_lines = [line["bbox"] for block in last.get_text("dict")["blocks"]
                              for line in block.get("lines", []) if line["bbox"][3] < credit.y0 - 1]
                top = sorted(body_lines, key=lambda b: b[1])[-2][1] - 3
                save_clip(last, fitz.Rect(29, top, last.rect.width-29, credit.y1+15), f"nachweis-{code.lower()}.webp")


if __name__ == "__main__":
    make_guides()
