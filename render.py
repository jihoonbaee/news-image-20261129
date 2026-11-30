"""Draw an original newspaper front page using Pillow's embedded font.

No starter assets, downloaded graphics, external fonts, or network are used.
Build dependency: Pillow 10.2.0. The judged Node entrypoint only decodes bytes.
"""

from __future__ import annotations

import base64
import hashlib
import io
import json
import unicodedata
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from content import (
    BADGE_LEGEND, DATE_LABEL, LEAD, LOCATIONS, MASTHEAD,
    NUMBERS, STORIES, TIMELINE,
)

ROOT = Path(__file__).resolve().parent
SCALE = 3
SIZE = 1024
PAPER = "#f7f3e9"
INK = "#18242b"
RED = "#ae3528"
MUTED = "#536165"
LINE = "#c5c2b8"
PALE = "#e3e5dd"
GOLD = "#efc958"
WHITE = "#ffffff"

IMAGE = Image.new("RGB", (SIZE * SCALE, SIZE * SCALE), PAPER)
DRAW = ImageDraw.Draw(IMAGE)
TEXT_BOXES: list[dict] = []


@lru_cache(maxsize=None)
def font(size: int) -> ImageFont.FreeTypeFont:
    """Pillow embeds this Aileron font; no system font file is opened."""
    return ImageFont.load_default(size=size * SCALE)


def rect(box, fill, outline=None, width=1):
    DRAW.rectangle(tuple(round(v * SCALE) for v in box), fill, outline, round(width * SCALE))


def line(points, fill=INK, width=1):
    DRAW.line([(round(x * SCALE), round(y * SCALE)) for x, y in points], fill, round(width * SCALE), joint="curve")


def polygon(points, fill, outline=None, width=1):
    pts = [(round(x * SCALE), round(y * SCALE)) for x, y in points]
    DRAW.polygon(pts, fill, outline, round(width * SCALE))


def ellipse(box, fill=None, outline=INK, width=1):
    DRAW.ellipse(tuple(round(v * SCALE) for v in box), fill, outline, round(width * SCALE))


def text(x, y, value, size, fill=INK, bold=False, max_width=None):
    # Aileron's embedded subset is ASCII. Compose acute accents as original
    # vector strokes over the correct base glyph instead of drawing tofu boxes.
    display = ""
    accents = []
    for char in value:
        decomposed = unicodedata.normalize("NFD", char)
        if len(decomposed) == 2 and decomposed[1] == "\u0301" and decomposed[0].isascii():
            accents.append(len(display))
            display += decomposed[0]
        elif char.isascii():
            display += char
        else:
            raise ValueError(f"Unsupported glyph {char!r} in {value!r}")
    stroke = max(1, round(size * SCALE * 0.021)) if bold else 0
    f = font(size)
    bbox = DRAW.textbbox((0, 0), display, font=f, stroke_width=stroke)
    width = (bbox[2] - bbox[0]) / SCALE
    height = (bbox[3] - bbox[1]) / SCALE
    if max_width is not None and width > max_width:
        raise ValueError(f"Text exceeds {max_width}px: {value!r} ({width:.1f}px)")
    if min(x, y) < 0 or x + width > SIZE or y + height > SIZE:
        raise ValueError(f"Text outside canvas: {value!r}")
    DRAW.text(
        (round(x * SCALE) - bbox[0], round(y * SCALE) - bbox[1]),
        display, font=f, fill=fill, stroke_width=stroke, stroke_fill=fill,
    )
    for index in accents:
        advance = DRAW.textlength(display[:index], font=f) / SCALE
        glyph = DRAW.textbbox((0, 0), display[index], font=f)
        gx = x + advance - bbox[0] / SCALE
        gy = y + (glyph[1] - bbox[1]) / SCALE
        line([(gx + size*.28, gy - size*.13), (gx + size*.48, gy - size*.30)], fill, max(1, size*.065))
    TEXT_BOXES.append({"text": value, "size": size, "box": [x, y, round(x + width, 2), round(y + height, 2)]})
    return width, height


def badge(x, y, label, size=12, dark=False):
    f = font(size)
    w = DRAW.textlength(label, font=f) / SCALE + 12
    color = RED if label == "CLAIM" else INK
    rect((x, y, x + w, y + 18), color if dark else PAPER, color)
    text(x + 6, y + 3, label, size, PAPER if dark else color)
    return w


def icon(kind, x, y):
    """Original line pictograms, in a 35 x 35 point local square."""
    def ln(points, color=INK, width=2):
        line([(x + a, y + b) for a, b in points], color, width)
    def rc(box, fill=None, outline=INK, width=2):
        rect(tuple((x if i % 2 == 0 else y) + v for i, v in enumerate(box)), fill, outline, width)
    if kind == "shield":
        polygon([(x+17,y+2),(x+32,y+7),(x+29,y+24),(x+17,y+33),(x+5,y+24),(x+2,y+7)], PAPER, INK, 2)
        ln([(10,16),(16,22),(25,11)], RED, 3)
    elif kind == "drone":
        ln([(6,7),(28,29)]); ln([(28,7),(6,29)])
        for dx,dy in [(5,6),(27,6),(5,28),(27,28)]:
            ellipse((x+dx-4,y+dy-3,x+dx+5,y+dy+3), PAPER, INK, 1.5)
        rc((13,13,21,23), RED, RED)
    elif kind in ("clinic", "health"):
        if kind == "clinic":
            rc((3,8,31,32), PAPER); ln([(10,8),(10,3),(24,3),(24,8)])
        else:
            ellipse((x+2,y+2,x+33,y+33), PAPER, INK, 2)
        rc((14,11,20,27), RED, RED); rc((9,16,25,22), RED, RED)
    elif kind == "plane":
        polygon([(x+18,y+1),(x+22,y+14),(x+34,y+22),(x+33,y+26),(x+21,y+23),(x+21,y+30),(x+26,y+33),(x+25,y+35),(x+17,y+33),(x+10,y+35),(x+9,y+33),(x+14,y+30),(x+14,y+23),(x+2,y+26),(x+1,y+22),(x+13,y+14)], INK)
    elif kind == "ballot":
        rc((3,19,32,33), PAPER); ln([(10,24),(25,24)])
        polygon([(x+11,y+1),(x+29,y+8),(x+21,y+24),(x+4,y+17)], PAPER, INK, 2)
        ln([(11,11),(14,16),(22,9)], RED, 2)
    elif kind == "quake":
        ln([(1,20),(7,20),(10,11),(14,30),(20,4),(25,25),(29,17),(35,17)], RED, 2)
        ln([(1,34),(35,34)], INK, 1)
    elif kind == "rocket":
        polygon([(x+20,y+1),(x+28,y+10),(x+26,y+24),(x+10,y+24),(x+9,y+11)], PAPER, INK, 2)
        ellipse((x+15,y+9,x+22,y+16), None, RED, 2)
        polygon([(x+10,y+17),(x+3,y+29),(x+11,y+27)], INK)
        polygon([(x+26,y+17),(x+33,y+29),(x+25,y+27)], INK)
        ln([(15,28),(17,35),(21,28)], RED, 2)
    elif kind == "down":
        ln([(2,2),(2,33),(34,33)], INK, 1.5)
        ln([(6,8),(14,16),(21,13),(32,28)], RED, 3)
        ln([(24,27),(32,28),(32,20)], RED, 3)
    elif kind == "justice":
        ln([(17,3),(17,32),(5,32),(29,32)], INK, 2)
        ln([(3,10),(31,10)], INK, 2)
        for cx in (7,27):
            ln([(cx,10),(cx-5,22),(cx+5,22),(cx,10)], RED, 1.5)


def draw_masthead():
    text(26, 17, "ONE DAY. A WORLD OF NEWS.", 15, MUTED)
    text(812, 17, "GLOBAL EDITION / 01", 15, MUTED, max_width=186)
    text(24, 39, MASTHEAD, 72, bold=True, max_width=664)
    line([(694,43),(694,101)], INK, 2)
    text(713, 49, "POLITICS / CONFLICT", 18, bold=True)
    text(713, 77, "SCIENCE / MONEY / LIFE", 17)
    rect((26,114,998,153), INK)
    text(40, 122, DATE_LABEL, 28, PAPER, bold=True, max_width=828)
    text(899, 127, "SUNDAY", 15, GOLD)


def draw_lead():
    text(26, 170, LEAD["kicker"], 20, RED, bold=True)
    badge(606,170,LEAD["badge"],12)
    for i, heading in enumerate(LEAD["headline"]):
        text(23, 197 + i*57, heading, 62, bold=True, max_width=685)
    for i, summary in enumerate(LEAD["summary"]):
        text(27, 314 + i*25, summary, 22, max_width=697)
    rect((753,170,998,378), RED)
    text(773, 185, LEAD["figure_party"], 25, PAPER, bold=True)
    text(769, 222, LEAD["figure"], 90, PAPER, bold=True, max_width=214)
    text(775, 320, LEAD["figure_label"], 17, PAPER, max_width=210)
    rect((775,350,974,355), GOLD)
    text(775, 364, "SPAIN / RIGHT-WING BLOC", 12, PAPER, max_width=214)


def draw_numbers():
    top, bottom, w = 392, 472, 162
    rect((26,top,998,bottom), INK)
    for i, item in enumerate(NUMBERS):
        x = 26 + i*w
        if i:
            line([(x,top+10),(x,bottom-10)], "#506066")
        text(x+10, top+9, item["value"], 34 if i!=3 else 31, PAPER, bold=True, max_width=144)
        text(x+10, top+48, item["label"], 11, PAPER, max_width=145)
        text(x+10, top+64, item["badge"], 10, GOLD if item["badge"]=="CLAIM" else "#cbd1cf")


def draw_briefs():
    top, row_h, col_w, gap = 488, 65, 473, 26
    # Row-major placement makes the left-to-right reading order unambiguous.
    for i, story in enumerate(STORIES):
        row, col = divmod(i,2)
        x, y = 26 + col*(col_w+gap), top + row*row_h
        icon(story["icon"],x,y+18)
        tx = x+46
        text(tx,y,story["section"],11,RED,bold=True)
        badge(x+col_w-80,y-3,story["badge"],10)
        text(tx,y+17,story["headline"],24,bold=True,max_width=col_w-46)
        text(tx,y+44,story["summary"],17,max_width=col_w-46)
        if row < 4:
            line([(x,y+61),(x+col_w,y+61)],LINE)
    line([(512,485),(512,810)],LINE)


def draw_map():
    text(26,824,"WHERE THE DAY HAPPENED",13,bold=True)
    text(415,825,"SCHEMATIC",10,MUTED)
    x0,y0,w,h = 29,855,511,87
    continents = [
        [(0.04,.17),(.12,.02),(.24,.04),(.29,.18),(.23,.29),(.23,.42),(.17,.50),(.15,.40),(.09,.38)],
        [(.20,.48),(.27,.53),(.30,.68),(.26,.90),(.23,1.0),(.22,.75),(.18,.56)],
        [(.34,.03),(.39,.01),(.38,.16),(.34,.18)],
        [(.44,.24),(.48,.17),(.54,.16),(.57,.24),(.55,.35),(.49,.37),(.44,.32)],
        [(.46,.39),(.55,.36),(.60,.47),(.58,.65),(.53,.93),(.49,.83),(.46,.61),(.43,.47)],
        [(.55,.14),(.64,.06),(.77,.06),(.91,.13),(.96,.23),(.86,.32),(.83,.43),(.77,.46),(.75,.65),(.69,.59),(.67,.43),(.62,.39),(.59,.29)],
        [(.79,.76),(.87,.70),(.92,.83),(.90,.96),(.83,.96),(.78,.87)],
        [(.90,.99),(.94,.93),(.96,.98)],
    ]
    for shape in continents:
        polygon([(x0+a*w,y0+b*h) for a,b in shape],PALE)
    for pin in LOCATIONS:
        x,y = x0+pin["x"]*w,y0+pin["y"]*h
        ellipse((x-3,y-3,x+3,y+3),RED,RED,1)
        lx,ly=x+pin["label_dx"],y+pin["label_dy"]
        text(lx,ly,pin["label"],12,INK,bold=True)


def draw_timeline():
    line([(562,820),(562,944)],LINE)
    text(580,824,"DAY FILE",13,bold=True)
    text(711,825,"UTC TIMES NOT SUPPLIED",11,MUTED)
    line([(587,858),(587,929)],RED,2)
    for i,event in enumerate(TIMELINE):
        y=854+i*43
        ellipse((583,y+2,591,y+10),PAPER,RED,2)
        text(602,y,event["period"],12,RED,bold=True)
        badge(918,y-3,event["badge"],9)
        text(602,y+18,event["text"],19,max_width=391)


def draw_legend():
    line([(26,956),(998,956)],INK,2)
    for i,(label,explanation) in enumerate(BADGE_LEGEND):
        x=26+i*249
        text(x,967,label,13,RED if label=="CLAIM" else INK,bold=True)
        for j,part in enumerate(explanation):
            text(x,985+j*16,part,14,MUTED,max_width=226)


def render():
    if len(STORIES) != 10:
        raise ValueError("The editorial grid must contain ten briefs")
    draw_masthead()
    draw_lead()
    draw_numbers()
    draw_briefs()
    line([(26,815),(998,815)],INK,2)
    draw_map()
    draw_timeline()
    draw_legend()
    final=IMAGE.resize((SIZE,SIZE),Image.Resampling.LANCZOS)
    payload=io.BytesIO()
    final.save(payload,format="PNG",optimize=True,compress_level=9)
    data=payload.getvalue()
    if len(data)>=1048576:
        raise ValueError("PNG must be under 1 MiB")
    (ROOT/"entry.png").write_bytes(data)
    (ROOT/"entry.png.b64").write_text(base64.b64encode(data).decode("ascii")+"\n",encoding="ascii")
    qa=ROOT/".qa"
    qa.mkdir(exist_ok=True)
    final.resize((300,300),Image.Resampling.LANCZOS).save(qa/"preview-300.png")
    (qa/"text-boxes.json").write_text(json.dumps(TEXT_BOXES,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"image":"entry.png","width":SIZE,"height":SIZE,"bytes":len(data),"sha256":hashlib.sha256(data).hexdigest(),"text_spans":len(TEXT_BOXES)}))


if __name__=="__main__":
    render()
