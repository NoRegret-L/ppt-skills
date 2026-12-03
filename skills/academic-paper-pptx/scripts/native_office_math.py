#!/usr/bin/env python3
"""Adapted from supplied V3.7: Pandoc LaTeX -> native PowerPoint OfficeMath.
Use only after OfficeCLI capability check; always verify actual rendered math.
"""
from __future__ import annotations
import shutil
import subprocess
import tempfile
import zipfile
from pathlib import Path
from lxml import etree

M = "http://schemas.openxmlformats.org/officeDocument/2006/math"
A = "http://schemas.openxmlformats.org/drawingml/2006/main"
A14 = "http://schemas.microsoft.com/office/drawing/2010/main"

def latex_to_word_omml(latex):
    if not latex or not latex.strip():
        raise ValueError("Empty LaTeX formula")
    exe = shutil.which("pandoc")
    if not exe:
        raise RuntimeError("Pandoc missing")
    with tempfile.TemporaryDirectory(prefix="office-native-math-") as td:
        src, docx = Path(td)/"equation.md", Path(td)/"equation.docx"
        src.write_text("$$\n"+latex.strip()+"\n$$\n", encoding="utf-8")
        run = subprocess.run([exe,str(src),"--from=markdown","--to=docx","--output",str(docx)],
                             capture_output=True,text=True,timeout=90)
        if run.returncode or "Could not convert TeX math" in run.stderr:
            raise RuntimeError("Pandoc rejected formula: "+run.stderr[-1500:])
        with zipfile.ZipFile(docx) as z:
            doc = etree.fromstring(z.read("word/document.xml"))
        found = doc.findall(".//{%s}oMath"%M)
        if len(found) != 1:
            raise RuntimeError("Expected exactly one native OMML equation")
        return etree.tostring(found[0],encoding="utf-8")

def math_node(latex, size_pt=24, color="111111"):
    if not (isinstance(color,str) and len(color)==6 and all(c in "0123456789abcdefABCDEF" for c in color)):
        raise ValueError("Math color must be RGB hex")
    if not 0 < size_pt <= 400:
        raise ValueError("Invalid Office font size")
    omml = etree.fromstring(latex_to_word_omml(latex))
    for run in omml.iter("{%s}r"%M):
        style = etree.Element("{%s}rPr"%A,lang="en-US",sz=str(round(size_pt*100)),dirty="0")
        fill = etree.SubElement(style,"{%s}solidFill"%A)
        etree.SubElement(fill,"{%s}srgbClr"%A,val=color.upper())
        etree.SubElement(style,"{%s}latin"%A,typeface="Cambria Math")
        mpr = run.find("{%s}rPr"%M)
        run.insert(list(run).index(mpr)+1 if mpr is not None else 0,style)
    wrapper = etree.Element("{%s}m"%A14,nsmap={"a14":A14,"m":M,"a":A})
    wrapper.append(omml)
    return wrapper

def add_native_math(slide,x,y,w,h,latex,name,size_pt=24,color="111111",align="center"):
    from pptx.util import Inches
    from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
    if align not in ("center","left","right"):
        raise ValueError("Unsupported alignment")
    node = math_node(latex,size_pt,color)
    shape = slide.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h))
    shape.name = name
    tf = shape.text_frame
    tf.clear()
    tf.word_wrap = False
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    para = tf.paragraphs[0]
    para.alignment = {"center":PP_ALIGN.CENTER,"left":PP_ALIGN.LEFT,"right":PP_ALIGN.RIGHT}[align]
    end = para._p.find("{%s}endParaRPr"%A)
    if end is not None:
        end.addprevious(node)
    else:
        para._p.append(node)
    if len(para._p.findall(".//{%s}oMath"%M)) != 1:
        raise RuntimeError("Native equation insertion failed")
    return shape
