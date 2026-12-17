# -*- coding: utf-8 -*-
"""Insert the three redesigned frames as Figures 5-7 into the Feature 1 report."""
import os

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

SRC = r"D:\Desktop\3423 Interaction\FigmaProjects\mypart"
EXPORT = os.path.join(SRC, "export", "time5")
DOCX = os.path.join(SRC, "COMP3423_Feature1_QuickServices_Ch1-4_EN.docx")

FIG5 = os.path.join(EXPORT, "F1-S1 Home.jpg")
FIG6 = os.path.join(EXPORT, "F1-S2 · Customised Space — before adding.jpg")
FIG7 = os.path.join(EXPORT, "F1-S3 Add shortcut.jpg")

doc = Document(DOCX)

caption_para = None
placeholder_paras = []
for p in doc.paragraphs:
    t = p.text.strip()
    if t.startswith("Figure 5"):
        caption_para = p
    if t.startswith("[paste capture here: S1 from the Figma export]") or \
       t.startswith("[paste capture here: S2 edit state]") or \
       t.startswith("[paste capture here: S3 search results"):
        placeholder_paras.append(p)

print("caption found:", bool(caption_para), "placeholders:", len(placeholder_paras))
assert caption_para is not None and len(placeholder_paras) == 3

# build the image row before the caption
new_p = caption_para.insert_paragraph_before()
new_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
new_p.paragraph_format.space_before = Pt(6)
new_p.paragraph_format.space_after = Pt(2)
for i, path in enumerate([FIG5, FIG6, FIG7]):
    if i:
        sp = new_p.add_run("   ")
        sp.font.size = Pt(8)
    new_p.add_run().add_picture(path, height=Cm(9.6))

# remove the three placeholder paragraphs
for p in placeholder_paras:
    p._element.getparent().remove(p._element)

# refresh the draft note
for p in doc.paragraphs:
    if p.text.startswith("Feature 1 draft."):
        for r in p.runs:
            r.text = ("Feature 1 draft. Figures 1–4 are the real-app captures; Figures 5–7 are the "
                      "redesigned screens exported from the Figma prototype at 402 × 874.")
        break

doc.save(DOCX)
print("saved")
