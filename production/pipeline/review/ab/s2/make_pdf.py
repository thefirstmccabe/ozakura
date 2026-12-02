"""Context PDF for the outside writers (Dec 1): the same five files the Claude writers read, in one PDF that
OpenRouter fetches by URL, since a ~97 KB prompt can't be passed inline through the fal tool. Usage:
python3 make_pdf.py OUT.pdf file1 file2 ..."""
import os, sys
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.pagesizes import landscape, letter

from reportlab.pdfbase.cidfonts import UnicodeCIDFont
import re
pdfmetrics.registerFont(TTFont("Noto", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))   # name kept; Latin text
pdfmetrics.registerFont(TTFont("IPAGothic", "/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf"))   # lines with Japanese
CJK = re.compile(r"[\u3000-\u30ff\u3400-\u9fff\uff00-\uffef]")
FS, LEAD = 7.5, 9.6
W, H = landscape(letter)
M = 28
out, files = sys.argv[1], sys.argv[2:]
c = canvas.Canvas(out, pagesize=(W, H))
c.setTitle("Ozakura context for 4.4: Chapters 1-3, speech sheets, syntax")
y = H - M
cur = ["Noto"]
def newline():
    global y
    y -= LEAD
    if y < M:
        c.showPage(); y = H - M
        c.setFont(cur[0], FS)   # a new page starts with no font
def draw(text):
    font = "IPAGothic" if CJK.search(text) else "Noto"
    cur[0] = font
    c.setFont(font, FS)
    width = W - 2 * M
    first = True
    while True:
        avail = width if first else width - 24
        if pdfmetrics.stringWidth(text, font, FS) <= avail:
            c.drawString(M if first else M + 24, y, text); newline(); return
        # break at the last space that fits
        lo = 1
        cut = len(text)
        while cut > 1 and pdfmetrics.stringWidth(text[:cut], font, FS) > avail:
            cut = text.rfind(" ", 0, cut - 1) if text.rfind(" ", 0, cut - 1) > 0 else cut - 1
        c.drawString(M if first else M + 24, y, text[:cut]); newline()
        text = text[cut:].lstrip(" "); first = False
for f in files:
    name = os.path.basename(f)
    for line in [f"===== {name} ====="] + open(f, encoding="utf-8").read().rstrip("\n").split("\n") + [f"===== end of {name} =====", ""]:
        # "|| -" (no Japanese) ends most script lines; PDF readers take a line-final "-" for hyphenation and join the
        # next line onto it, so the PDF shows it as "|| ‑" (U+2011, a non-breaking hyphen); the brief says to write "|| -"
        line = line.replace("\t", "    ")
        if line.rstrip().endswith(" -"):
            line = line.rstrip()[:-1] + "\u2011"
        draw(line)
c.save()
