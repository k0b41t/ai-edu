"""Turn a markdown guide into a branded PDF in the AI Education document style.

Usage:
    python3 md2pdf.py GUIDE.md [OUT.pdf]

Requirements: Python 3, reportlab, markdown-it-py, Pillow (pip install reportlab markdown-it-py pillow).
The house style is described in ../style-guide.md. This file is the single place the style lives in code.

Front matter (between --- lines at the top of the markdown file):
    title: Bot Builder
    doc_type: Student Guide              # Student Guide | Scenario | Project (title bar label and footer)
    meta: [Team project, 3 class periods, Teams of 3 to 5, AP CSP / ECS]
    course: AP CSP / ECS                 # shown in the footer
    band: 9-12                           # TK-2 | 3-5 | 6-8 | 9-12 (puts that band's robot in the title bar)
    updated: 2026-12-08
    stats: ["24 | parts to build from", "512 | possible bots"]   # optional key-number tiles under the mission

Markdown it understands:
    # H1                     dropped (the title comes from front matter)
    ## Section               section heading with the heading rule
    ### Subsection           smaller heading, no rule
    > **Your mission**       the mission box (first block of every guide)
    > **Tip** / **Heads up** / **Note**   callouts
    > **The situation**      Scenario story box (neutral tint, Night edge)
    > **AI use**             Project AI-use rules (lavender)
    - [ ] item               checklist
    1. item under "## Reflection"         fillable answer boxes
    ```text Caption          code block; words after the language become its label
    ![Figure 1. Caption](url)            figure with caption
    tables                   a table whose header includes "Proficient" gets the scoring style
"""
import datetime
import os
import re
import sys
import urllib.request
from io import BytesIO

import markdown_it
from PIL import Image as PILImage
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas as rl_canvas
from reportlab.platypus import (BaseDocTemplate, CondPageBreak, Flowable, Frame, Image, KeepTogether, PageTemplate,
                                Paragraph, Spacer, Table, TableStyle)

HERE = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.dirname(HERE)                      # resources/brand/documents
BRAND = os.path.dirname(DOCS)                     # resources/brand
REPO = os.path.dirname(os.path.dirname(BRAND))    # ai-edu
WORKSPACE = os.path.dirname(REPO)                 # folder holding ai-edu and the course repos

# ---------------- style tokens (keep in step with style-guide.md) ----------------
FONTS = os.path.join(DOCS, "fonts")
for n in ["Orbitron-Bold", "Lexend-Bold", "Lexend-SemiBold", "Lexend-Regular", "AtkinsonHyperlegible-Regular",
          "AtkinsonHyperlegible-Bold", "JetBrainsMono-Regular"]:
    pdfmetrics.registerFont(TTFont(n, os.path.join(FONTS, n + ".ttf")))
pdfmetrics.registerFontFamily("AtkinsonHyperlegible-Regular", normal="AtkinsonHyperlegible-Regular",
                              bold="AtkinsonHyperlegible-Bold", italic="AtkinsonHyperlegible-Regular",
                              boldItalic="AtkinsonHyperlegible-Bold")
TITLE, HEAD, BODY, BODY_B, CODE = ("Orbitron-Bold", "Lexend-SemiBold", "AtkinsonHyperlegible-Regular",
                                   "AtkinsonHyperlegible-Bold", "JetBrainsMono-Regular")

NIGHT = colors.HexColor("#0f1020")
CYAN, PURPLE, MAG = colors.HexColor("#22d3ee"), colors.HexColor("#a78bfa"), colors.HexColor("#f472d0")
MUTED = colors.HexColor("#5b6078")
RULE = colors.HexColor("#dfe1ee")
META = colors.HexColor("#c9c4f5")
TINT = {"cyan": colors.HexColor("#f2fcfe"), "lavender": colors.HexColor("#f8f6ff"), "pink": colors.HexColor("#fef6fb"),
        "neutral": colors.HexColor("#f4f5f9")}
CODE_BG = colors.HexColor("#f3f5fa")
INLINE_CODE_BG = "#eceff7"
LINK = "#6d28d9"
TABLE_HEAD = colors.HexColor("#eefafd")
TABLE_STRIPE = colors.HexColor("#f1f0f9")
SCORE_HEAD = (colors.HexColor("#0b4a5c"), colors.HexColor("#2a1a6b"))

PW, PH = letter
SIDE, TOP, BOTTOM = 0.375 * inch, 0.7 * inch, 0.7 * inch
W = PW - 2 * SIDE
TITLE_BAR = 1.55 * inch
HEADING_RULE = 0.66          # share of the text width

BODY_SIZE, MIN_SIZE = 12, 9  # body text; nothing smaller than MIN_SIZE
body = ParagraphStyle("body", fontName=BODY, fontSize=BODY_SIZE, leading=16.8, textColor=NIGHT, spaceAfter=7)
lead = ParagraphStyle("lead", parent=body, fontSize=12.5, leading=17.5, spaceAfter=0)
small = ParagraphStyle("small", parent=body, fontSize=9.5, leading=13, textColor=MUTED, spaceAfter=4)
cell = ParagraphStyle("cell", parent=body, fontSize=10, leading=13.4, spaceAfter=0)
cell_b = ParagraphStyle("cellb", parent=cell, fontName=BODY_B)
cell_h = ParagraphStyle("cellh", parent=cell, fontName=HEAD, fontSize=10)
cell_hw = ParagraphStyle("cellhw", parent=cell_h, textColor=colors.white)
h3 = ParagraphStyle("h3", fontName=HEAD, fontSize=13, leading=16, textColor=NIGHT, spaceBefore=6, spaceAfter=4)

CALLOUTS = {  # label (lowercase) -> tint, line color, edge, label size, paragraph style
    "your mission": ("cyan", CYAN, "gradient", 15, lead),
    "tip": ("lavender", PURPLE, "solid", 11, body),
    "note": ("lavender", PURPLE, "solid", 11, body),
    "heads up": ("pink", MAG, "solid", 11, body),
    "the situation": ("neutral", NIGHT, "solid", 13, lead),   # Scenario: the story box
    "ai use": ("lavender", PURPLE, "solid", 11, body),         # Project: AI-use rules
}
ROBOTS = {"TK-2": ("blip/poses/blip-learning.png", "GRADES TK–2"),
          "3-5": ("ping/poses/ping-learning.png", "GRADES 3–5"),
          "6-8": ("jank/poses/jank-listening.png", "GRADES 6–8"),
          "9-12": ("proto/poses/proto-ready.png", "GRADES 9–12")}


# ---------------- drawing helpers ----------------
def gradient(c, x, y, w, h, stops=(CYAN, PURPLE, MAG), positions=None, vertical=False):
    p = c.beginPath(); p.rect(x, y, w, h)
    c.saveState(); c.clipPath(p, stroke=0, fill=0)
    if vertical:
        c.linearGradient(x, y + h, x, y, stops, positions, extend=False)
    else:
        c.linearGradient(x, y, x + w, y, stops, positions, extend=False)
    c.restoreState()


def spaced(c, x, y, text, font, size, color, spacing):
    t = c.beginText(x, y); t.setFont(font, size); t.setFillColor(color); t.setCharSpace(spacing)
    t.textOut(text); t.setCharSpace(0); c.drawText(t)


class H2(Flowable):
    def __init__(self, text):
        super().__init__(); self.text = text; self.keepWithNext = 1
    def wrap(self, aw, ah):
        return aw, 34
    def getSpaceBefore(self):
        return 10
    def draw(self):
        c = self.canv
        c.setFont(HEAD, 16); c.setFillColor(NIGHT); c.drawString(0, 12, self.text)
        gradient(c, 0, 4, W * HEADING_RULE, 1.8, (CYAN, PURPLE, MAG, colors.white), (0, .3, .62, 1))


class Callout(Flowable):
    def __init__(self, label, blocks, kind):
        super().__init__()
        tint, self.line, self.edge, self.size, style = CALLOUTS.get(kind, CALLOUTS["note"])
        self.label, self.tint = label, TINT[tint]
        self.blocks = [b if isinstance(b, Flowable) else Paragraph(b, style) for b in blocks]
    def wrap(self, aw, ah):
        self.aw = aw; self.inner = aw - 6 - 34
        self.hs = [b.wrap(self.inner, ah)[1] for b in self.blocks]
        self.h = 14 + self.size + 18 + sum(self.hs) + 6 * (len(self.blocks) - 1) + 14
        return aw, self.h
    def draw(self):
        c, h, aw = self.canv, self.h, self.aw
        card = c.beginPath(); card.roundRect(0, 0, aw, h, 8)
        c.saveState(); c.clipPath(card, stroke=0, fill=0)
        c.setFillColor(self.tint); c.rect(0, 0, aw, h, stroke=0, fill=1)
        e = c.beginPath(); e.rect(0, 0, 6, h); c.clipPath(e, stroke=0, fill=0)
        if self.edge == "gradient":
            c.linearGradient(0, h, 0, 0, (CYAN, PURPLE, MAG), (0, .5, 1), extend=False)
        else:
            c.setFillColor(self.line); c.rect(0, 0, 6, h, stroke=0, fill=1)
        c.restoreState()
        x0 = 22
        spaced(c, x0, h - 14 - self.size, self.label.upper(), HEAD, self.size, NIGHT, self.size * 0.11)
        gradient(c, x0, h - 14 - self.size - 8, self.inner * 0.6, 1.6, (self.line, self.tint), (0, 1))
        y = h - 14 - self.size - 18
        for b, bh in zip(self.blocks, self.hs):
            y -= bh; b.drawOn(c, x0, y); y -= 6


class Stats(Flowable):
    def __init__(self, items):
        super().__init__(); self.items = items
    def wrap(self, aw, ah):
        self.aw = aw; return aw, 64
    def draw(self):
        c = self.canv; n = len(self.items); gap = 10; w = (self.aw - gap * (n - 1)) / n
        for i, (num, lab) in enumerate(self.items):
            x = i * (w + gap)
            c.setFillColor(colors.white); c.setStrokeColor(RULE); c.setLineWidth(0.8)
            c.roundRect(x, 0, w, 62, 8, stroke=1, fill=1)
            gradient(c, x + 14, 50, 26, 3)
            c.setFillColor(NIGHT); c.setFont(TITLE, 22); c.drawString(x + 14, 22, num)
            c.setFillColor(MUTED); c.setFont(BODY, MIN_SIZE + 0.5); c.drawString(x + 14, 9, lab)


class CodeBlock(Flowable):
    LINE = 13.6
    def __init__(self, lines, caption=None):
        super().__init__(); self.lines, self.caption = lines, caption
    def wrap(self, aw, ah):
        self.aw = aw; self.h = 16 + self.LINE * len(self.lines) + (15 if self.caption else 0)
        return aw, self.h
    def getSpaceAfter(self):
        return 9
    def draw(self):
        c, h = self.canv, self.h
        c.setFillColor(CODE_BG); c.roundRect(0, 0, self.aw, h, 6, stroke=0, fill=1)
        c.setFillColor(CYAN); c.rect(0, 0, 3, h, stroke=0, fill=1)
        y = h - 8
        if self.caption:
            spaced(c, 14, y - 8, self.caption.upper(), HEAD, MIN_SIZE, MUTED, 0.8); y -= 15
        c.setFillColor(NIGHT); c.setFont(CODE, 9.5)
        for ln in self.lines:
            y -= self.LINE; c.drawString(14, y + 3.5, ln)


class Check(Flowable):
    def __init__(self, markup):
        super().__init__(); self.p = Paragraph(markup, body)
    def wrap(self, aw, ah):
        self.ph = self.p.wrap(aw - 26, ah)[1]; return aw, self.ph + 3
    def draw(self):
        c = self.canv; c.setStrokeColor(CYAN); c.setLineWidth(1.5)
        c.roundRect(2, self.ph - 14, 12, 12, 2.5, stroke=1, fill=0)
        self.p.drawOn(c, 26, 0)


class AnswerField(Flowable):
    count = 0
    def __init__(self, markup, height=62):
        super().__init__(); self.p, self.fh = Paragraph(markup, body), height
        AnswerField.count += 1; self.name = f"answer_{AnswerField.count}"
    def wrap(self, aw, ah):
        self.aw = aw; self.ph = self.p.wrap(aw, ah)[1]; return aw, self.ph + self.fh + 6
    def draw(self):
        self.p.drawOn(self.canv, 0, self.fh + 4)
        self.canv.acroForm.textfield(name=self.name, tooltip=re.sub("<[^>]+>", "", self.p.text)[:80], x=0, y=0,
                                     width=self.aw, height=self.fh, borderColor=RULE,
                                     fillColor=colors.HexColor("#fbfbfe"), textColor=NIGHT, borderWidth=0.8,
                                     fontName="Helvetica", fontSize=11, fieldFlags="multiline", relative=True)


class ScoreTable(Flowable):
    def __init__(self, t):
        super().__init__(); self.t = t
    def wrap(self, aw, ah):
        self.w, self.h = self.t.wrap(aw, ah); return self.w, self.h
    def draw(self):
        c = self.canv; hh = self.t._rowHeights[0]
        p = c.beginPath(); p.roundRect(0, self.h - hh, self.w, hh, 5)
        c.saveState(); c.clipPath(p, stroke=0, fill=0)
        c.linearGradient(0, 0, self.w, 0, SCORE_HEAD, (0, 1), extend=False)
        c.restoreState()
        self.t.drawOn(c, 0, 0)


def make_table(rows):
    score = any("proficient" in re.sub("<[^>]+>", "", h).lower() for h in rows[0])
    first_bold = score or len(rows[0]) >= 3
    data = []
    for r, row in enumerate(rows):
        out = []
        for j, txt in enumerate(row):
            st = (cell_hw if score else cell_h) if r == 0 else (cell_b if (first_bold and j == 0) else cell)
            out.append(Paragraph(txt, st))
        data.append(out)
    ncol = len(rows[0])
    if score:
        first = 1.45 * inch; widths = [first] + [(W - first) / (ncol - 1)] * (ncol - 1)
    else:
        lens = [max(len(re.sub("<[^>]+>", "", r[j])) for r in rows) for j in range(ncol)]
        tot = sum(min(l, 70) for l in lens) or 1
        widths = [W * min(l, 70) / tot for l in lens]
        widths = [max(w, 1.0 * inch) for w in widths]; k = W / sum(widths); widths = [w * k for w in widths]
    t = Table(data, colWidths=widths, repeatRows=1)
    st = [("LINEBELOW", (0, 0), (-1, -1), 0.6, RULE), ("VALIGN", (0, 0), (-1, -1), "TOP"),
          ("TOPPADDING", (0, 0), (-1, -1), 6), ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
          ("LEFTPADDING", (0, 0), (-1, -1), 8), ("RIGHTPADDING", (0, 0), (-1, -1), 8)]
    if not score:
        st.append(("BACKGROUND", (0, 0), (-1, 0), TABLE_HEAD))
    for r in range(2, len(rows), 2):
        st.append(("BACKGROUND", (0, r), (-1, r), TABLE_STRIPE))
    t.setStyle(TableStyle(st))
    return ScoreTable(t) if score else t


def bullet_items(items, numbered=False):
    out = []
    for i, t in enumerate(items, 1):
        mark = f'<font face="{HEAD}" color="#0891b2">{i}.</font>' if numbered else '<font color="#22d3ee" size="14">•</font>'
        out.append(Paragraph(f"<bullet>{mark}</bullet>{t}",
                             ParagraphStyle("li", parent=body, leftIndent=20, bulletIndent=2, spaceAfter=4,
                                            bulletFontName=HEAD if numbered else BODY)))
    return out


# ---------------- markdown -> flowables ----------------
def load_image(src, base):
    m = re.match(r"https://raw\.githubusercontent\.com/[^/]+/([^/]+)/[^/]+/(.+)", src)
    if m:
        local = os.path.join(WORKSPACE, m.group(1), m.group(2))
        if os.path.exists(local):
            return local
    if src.startswith("http"):
        return BytesIO(urllib.request.urlopen(src).read())
    return os.path.join(base, src)


def inline(tok):
    out = []
    for ch in tok.children or []:
        t = ch.type
        if t == "text":
            out.append(ch.content.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))
        elif t == "code_inline":
            code = ch.content.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")
            out.append(f'<font face="{CODE}" size="10.2" backColor="{INLINE_CODE_BG}">&nbsp;{code}&nbsp;</font>')
        elif t in ("strong_open", "strong_close"):
            out.append("<b>" if t.endswith("open") else "</b>")
        elif t in ("em_open", "em_close"):
            out.append("<i>" if t.endswith("open") else "</i>")
        elif t == "link_open":
            out.append(f'<a href="{ch.attrs.get("href")}" color="{LINK}"><u>')
        elif t == "link_close":
            out.append("</u></a>")
        elif t in ("softbreak", "hardbreak"):
            out.append(" " if t == "softbreak" else "<br/>")
        elif t == "image":
            out.append("")
    return "".join(out)


def parse_front_matter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return {}, text
    fm = {}
    for line in m.group(1).splitlines():
        if ":" not in line:
            continue
        k, v = line.split(":", 1); v = v.strip()
        if v.startswith("[") and v.endswith("]"):
            v = [x.strip().strip('"').strip("'") for x in re.findall(r'"[^"]*"|\'[^\']*\'|[^,\[\]]+', v[1:-1]) if x.strip()]
        fm[k.strip()] = v.strip('"') if isinstance(v, str) else v
    return fm, text[m.end():]


def build_story(md_text, base, fm):
    md = markdown_it.MarkdownIt("commonmark").enable("table")
    toks = md.parse(md_text)
    story, i, section, figure_n = [Spacer(1, TITLE_BAR - TOP + 0.31 * inch)], 0, "", 0
    first_box_done = False

    def take_until(close_type, start):
        depth, j = 0, start
        while j < len(toks):
            if toks[j].type == toks[start].type:
                depth += 1
            elif toks[j].type == close_type:
                depth -= 1
                if depth == 0:
                    return j
            j += 1
        return j

    def list_items(start, end):
        items, j = [], start + 1
        while j < end:
            if toks[j].type == "list_item_open":
                k = take_until("list_item_close", j)
                parts = [inline(toks[x]) for x in range(j, k) if toks[x].type == "inline"]
                items.append(" ".join(parts)); j = k
            j += 1
        return items

    while i < len(toks):
        t = toks[i]
        if t.type == "heading_open":
            text = inline(toks[i + 1]); level = t.tag
            if level == "h2":
                section = re.sub("<[^>]+>", "", text).strip().lower()
                story.append(H2(re.sub("<[^>]+>", "", text)))
            elif level == "h3":
                story.append(Paragraph(text, h3))
            i += 3; continue
        if t.type == "paragraph_open":
            tok = toks[i + 1]
            imgs = [ch for ch in (tok.children or []) if ch.type == "image"]
            if imgs and not re.sub(r"\s", "", inline(tok)):
                im = imgs[0]; src = im.attrs.get("src"); alt = im.content or ""
                path = load_image(src, base)
                iw, ih = PILImage.open(path).size
                if hasattr(path, "seek"):
                    path.seek(0)
                maxw = W * 0.82; maxh = 2.2 * inch
                s = min(maxw / iw, maxh / ih)
                figure_n += 1
                cap = alt if re.match(r"figure\s*\d", alt, re.I) else f"Figure {figure_n}. {alt}"
                cap = re.sub(r"^(Figure\s*\d+\.)", r"<b>\1</b>", cap, flags=re.I)
                story.append(KeepTogether([Image(path, iw * s, ih * s, hAlign="LEFT"), Spacer(1, 3), Paragraph(cap, small)]))
            else:
                nxt = toks[i + 3].type if i + 3 < len(toks) else ""
                st = body
                if nxt in ("table_open", "fence", "bullet_list_open", "ordered_list_open"):
                    st = ParagraphStyle("bodyk", parent=body, keepWithNext=1)
                story.append(Paragraph(inline(tok), st))
            i += 3; continue
        if t.type == "blockquote_open":
            end = take_until("blockquote_close", i)
            blocks, label = [], "Note"
            j = i + 1
            while j < end:
                if toks[j].type == "inline":
                    html = inline(toks[j])
                    m = re.match(r"^<b>([^<]{1,40})</b>\s*(.*)$", html, re.S)
                    if not blocks and m:
                        label = m.group(1).strip().rstrip(":")
                        if m.group(2).strip():
                            blocks.append(m.group(2).strip())
                    else:
                        blocks.append(html)
                j += 1
            kind = label.lower() if label.lower() in CALLOUTS else "note"
            story.append(Callout(label, blocks, kind)); story.append(Spacer(1, 10))
            if kind == "your mission" and not first_box_done:
                first_box_done = True
                stats = fm.get("stats") or []
                if stats:
                    story.append(Stats([tuple(x.strip() for x in s.split("|", 1)) for s in stats]))
                    story.append(Spacer(1, 6))
            i = end + 1; continue
        if t.type in ("bullet_list_open", "ordered_list_open"):
            end = take_until(t.type.replace("open", "close"), i)
            items = list_items(i, end)
            if t.type == "bullet_list_open" and items and all(re.match(r"^\[ \]\s", x) for x in items):
                story += [Check(x[4:]) for x in items]
            elif t.type == "ordered_list_open" and section.startswith("reflection"):
                for n, x in enumerate(items, 1):
                    story += [AnswerField(f"<b>{n}.</b> {x}"), Spacer(1, 6)]
            else:
                story += bullet_items(items, numbered=t.type.startswith("ordered"))
            story.append(Spacer(1, 4))
            i = end + 1; continue
        if t.type == "fence":
            info = t.info.split(None, 1)
            caption = info[1] if len(info) > 1 else None
            story.append(CodeBlock(t.content.rstrip("\n").split("\n"), caption))
            i += 1; continue
        if t.type == "table_open":
            end = take_until("table_close", i)
            rows, row = [], None
            for j in range(i, end):
                if toks[j].type == "tr_open":
                    row = []
                elif toks[j].type == "inline":
                    row.append(inline(toks[j]))
                elif toks[j].type == "tr_close":
                    rows.append(row)
            tbl = make_table(rows)
            story.append(tbl); story.append(Spacer(1, 10))
            i = end + 1; continue
        if t.type == "hr":
            story.append(Spacer(1, 8))
        i += 1
    return story


# ---------------- page furniture ----------------
def make_canvas(fm):
    title = fm.get("title", "Untitled")
    doc_type = fm.get("doc_type", "Student Guide")
    meta = fm.get("meta") or []
    course = fm.get("course", "")
    upd = fm.get("updated") or datetime.date.today().isoformat()
    try:
        upd_txt = datetime.date.fromisoformat(str(upd)).strftime("%b %-d, %Y")
    except ValueError:
        upd_txt = str(upd)
    robot = ROBOTS.get(str(fm.get("band", "")))
    logo = ImageReader(os.path.join(BRAND, "logo-1024.png"))
    robot_img = ImageReader(os.path.join(BRAND, "character", robot[0])) if robot else None

    class C(rl_canvas.Canvas):
        def __init__(self, *a, **k):
            super().__init__(*a, **k); self._saved = []
        def showPage(self):
            self._saved.append(dict(self.__dict__)); self._startPage()
        def save(self):
            n = len(self._saved)
            for st in self._saved:
                self.__dict__.update(st); self.furniture(n); super().showPage()
            super().save()
        def furniture(self, total):
            c, pg = self, self._pageNumber
            c.saveState()
            if pg == 1:
                c.setFillColor(NIGHT); c.rect(0, PH - TITLE_BAR, PW, TITLE_BAR, stroke=0, fill=1)
                gradient(c, 0, PH - TITLE_BAR - 5, PW, 5)
                c.drawImage(logo, SIDE + 0.08 * inch, PH - TITLE_BAR + 0.36 * inch, 0.84 * inch, 0.84 * inch, mask="auto")
                x = SIDE + 1.12 * inch
                spaced(c, x, PH - 0.5 * inch, f"AI EDUCATION  ·  {doc_type.upper()}", HEAD, MIN_SIZE, CYAN, 1.2)
                c.setFillColor(colors.white); c.setFont(TITLE, 27); c.drawString(x, PH - 0.95 * inch, title)
                c.setFillColor(META); c.setFont(BODY, 11); c.drawString(x, PH - 1.2 * inch, "  ·  ".join(meta))
                if robot_img:
                    iw, ih = robot_img.getSize(); mh = 1.0 * inch; mw = mh * iw / ih
                    if mw > 0.95 * inch:
                        mw = 0.95 * inch; mh = mw * ih / iw
                    c.drawImage(robot_img, PW - SIDE - 0.1 * inch - mw, PH - TITLE_BAR + 0.86 * inch - mh / 2,
                                mw, mh, mask="auto")
                    c.setFillColor(colors.HexColor("#8f93b3")); c.setFont(HEAD, MIN_SIZE)
                    c.drawRightString(PW - SIDE - 0.05 * inch, PH - TITLE_BAR + 0.2 * inch, robot[1])
            else:
                gradient(c, 0, PH - 6, PW, 6)
                c.setFillColor(MUTED); c.setFont(HEAD, MIN_SIZE); c.drawString(SIDE, PH - 0.38 * inch, title)
                c.setFont(BODY, MIN_SIZE); c.drawRightString(PW - SIDE, PH - 0.38 * inch, doc_type)
            c.setStrokeColor(RULE); c.setLineWidth(0.6); c.line(SIDE, 0.52 * inch, PW - SIDE, 0.52 * inch)
            c.setFillColor(MUTED); c.setFont(BODY, MIN_SIZE)
            c.drawString(SIDE, 0.34 * inch, "  ·  ".join(x for x in (title, doc_type, course) if x))
            c.drawRightString(PW - SIDE, 0.34 * inch, f"Updated {upd_txt}  ·  Page {pg} of {total}")
            c.restoreState()
    return C


def keep_groups(story):
    """Bind each heading (and any intro paragraph marked keepWithNext) to the block that follows it."""
    def sticky(f):
        if isinstance(f, H2):
            return True
        return isinstance(f, Paragraph) and getattr(f.style, "keepWithNext", 0)
    out, buf = [], []
    for f in story:
        if isinstance(f, CondPageBreak) and not buf:
            out.append(f); continue
        if sticky(f) or (buf and isinstance(f, Spacer)):
            buf.append(f); continue
        if buf:
            fh = f.wrap(W, PH)[1]
            head_h = sum(b.wrap(W, PH)[1] for b in buf)
            if fh <= 2.4 * inch:                      # small block: keep it whole with its heading
                out.append(KeepTogether(buf + [f]))
            else:                                    # big block: just make sure the heading isn't stranded
                out.append(CondPageBreak(head_h + 1.3 * inch)); out += buf + [f]
            buf = []
        else:
            out.append(f)
    return out + buf


def convert(md_path, out_path):
    text = open(md_path, encoding="utf-8").read()
    fm, body_md = parse_front_matter(text)
    story = keep_groups(build_story(body_md, os.path.dirname(os.path.abspath(md_path)), fm))
    doc = BaseDocTemplate(out_path, pagesize=letter, leftMargin=SIDE, rightMargin=SIDE, topMargin=TOP,
                          bottomMargin=BOTTOM, title=f'{fm.get("title", "")} · {fm.get("doc_type", "")}',
                          author="AI Education guide", subject=fm.get("course", ""))
    frame = Frame(SIDE, BOTTOM, W, PH - TOP - BOTTOM, id="f", leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    doc.addPageTemplates([PageTemplate(id="p", frames=[frame])])
    doc.build(story, canvasmaker=make_canvas(fm))
    return out_path


if __name__ == "__main__":
    src = sys.argv[1]
    out = sys.argv[2] if len(sys.argv) > 2 else os.path.splitext(src)[0] + ".pdf"
    print("Wrote", convert(src, out))
