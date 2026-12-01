#!/usr/bin/env python3
"""Render short, paired extracts of the Word lesson with real OOXML formatting.

Needs python-docx, PyMuPDF, Pillow, LibreOffice (soffice) and Aptos.
Optional --screenshots reads the two teacher-supplied PNG files locally.
Only small, preselected UI regions can reach the public output directory.
"""
from __future__ import annotations

import argparse
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

import fitz
from PIL import Image
from docx.shared import Cm, Pt

from materials import TOPICS, add_square_picture, base_document, bullet_numbering, make_bullet

ROOT = Path(__file__).resolve().parents[2]
ASSETS = ROOT / "dist/assets/week49"
OUT = ASSETS / "visual"
PHOTO = ASSETS / "media/smartphone-fotografieren.jpg"
TOPIC = TOPICS[0]
BLOCKS = [value for _, value in TOPIC["blocks"]]


def excerpt():
    doc = base_document(formatted=True)
    section = doc.sections[0]
    section.page_width = Cm(15.8)
    section.left_margin = section.right_margin = section.top_margin = Cm(.65)
    bullet_numbering(doc)
    return doc


def text_sample(doc, after):
    text = "Oft verbessert bereits ein kleiner Wechsel des Standorts das Bild."
    para = doc.add_paragraph()
    before, highlight, rest = text.partition("Wechsel des Standorts")
    para.add_run(before)
    para.add_run(highlight).bold = after
    para.add_run(rest)
    para = doc.add_paragraph()
    para.add_run("Achten Sie auch auf den ")
    para.add_run("Hintergrund").bold = after
    para.add_run(".")


def list_sample(doc, after):
    for item in BLOCKS[6:10]:
        para = doc.add_paragraph(item, "List Bullet" if after else "Normal")
        if after:
            make_bullet(para)
            para.paragraph_format.space_after = Pt(6)
        else:
            para.paragraph_format.space_after = Pt(0)
            para.paragraph_format.line_spacing = 1


def heading_sample(doc, after):
    doc.add_paragraph(TOPIC["title"], "Title" if after else "Normal")
    doc.add_paragraph(BLOCKS[0].partition(" Ein Gegenstand")[0])
    doc.add_paragraph(BLOCKS[1], "Überschrift" if after else "Normal")
    doc.add_paragraph(BLOCKS[2].partition(". ")[0] + ".")


def layout_sample(doc, layout, added):
    if added:
        doc.add_paragraph("Vergleichen Sie mehrere Aufnahmen desselben Motivs.")
    doc.add_paragraph(BLOCKS[4], "Überschrift")
    para = doc.add_paragraph()
    if layout == "inline":
        para.add_run().add_picture(str(PHOTO), width=Cm(5.5))
    para.add_run(BLOCKS[5])
    if layout == "square":
        add_square_picture(para, PHOTO, width_cm=5.5)
    for item in BLOCKS[6:9]:
        make_bullet(doc.add_paragraph(item, "List Bullet"))


def prepare_docx(temp):
    for n in range(2, 8):
        for state in ("vorher", "nachher"):
            after = state == "nachher"
            doc = excerpt()
            if n == 2:
                text_sample(doc, after)
            elif n == 3:
                list_sample(doc, after)
            elif n == 4:
                heading_sample(doc, after)
            else:
                layouts = {5: ("none", "inline"), 6: ("inline", "square"), 7: ("square", "square")}
                layout_sample(doc, layouts[n][after], added=n == 7 and after)
            doc.save(temp / f"p{n}-{state}.docx")


def render(temp):
    broken = ASSETS / "materials/W5_Formatierung_pruefen.docx"
    subprocess.run(["soffice", "-env:UserInstallation=" + (temp / "profile").as_uri(),
                    "--headless", "--convert-to", "pdf", "--outdir", str(temp),
                    *sorted(str(p) for p in temp.glob("*.docx")), str(broken)], check=True)
    # Retain the same frame within each pair so changes in flow stay visible.
    for n in range(2, 8):
        states = ("vorher", "nachher")
        docs = [fitz.open(temp / f"p{n}-{s}.pdf") for s in states]
        for document in docs:
            if len(document) != 1:
                raise ValueError("A comparison extract should fit on one page")
        bottom = max(block["bbox"][3] for doc in docs
                     for block in doc[0].get_text("dict")["blocks"])
        clip = fitz.Rect(0, 0, docs[0][0].rect.width, bottom + 17)
        for state, document in zip(states, docs):
            save_image(document[0], clip, f"p{n}-{state}.webp")
            document.close()
    with fitz.open(temp / (broken.stem + ".pdf")) as document:
        page = document[0]
        top = page.search_for("Vor dem Auslösen")[0].y0 - 8
        bottom = page.search_for("Auslösen ruhig.")[0].y1 + 10
        save_image(page, fitz.Rect(24, top, page.rect.width - 24, bottom), "w5-fehler.webp")


def save_image(page, clip, name):
    pm = page.get_pixmap(clip=clip, matrix=fitz.Matrix(2.4, 2.4), alpha=False)
    Image.frombytes("RGB", (pm.width, pm.height), pm.samples).save(OUT / name, quality=91, method=6)


def crop_originals(directory):
    files = ["image(20261130-162456).png", "image(20261130-162535).png"]
    crops = {
        "word-speichern-unter": (1, (7, 410, 231, 530)),
        "word-schnellzugriff": (0, (341, 8, 519, 65)),
        "word-absatz": (0, (501, 117, 586, 266)),
        "word-formatvorlagen": (0, (584, 117, 740, 266)),
        "word-einfuegen": (0, (4, 69, 280, 116)),
    }
    for name, (index, region) in crops.items():
        with Image.open(directory / files[index]) as original:
            # New output has no inherited metadata or content outside the crop.
            crop = original.crop(region).convert("RGB")
            crop.info.clear()
            crop.save(OUT / f"{name}.png", optimize=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--screenshots", type=Path)
    args = parser.parse_args()
    OUT.mkdir(exist_ok=True)
    with TemporaryDirectory(prefix="word49-examples-") as tmp:
        prepare_docx(Path(tmp))
        render(Path(tmp))
    if args.screenshots:
        crop_originals(args.screenshots)
