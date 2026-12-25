"""Small drawing layer: one description, written both as SVG and as a PowerPoint slide with native, editable shapes."""
from html import escape
from pathlib import Path
from PIL import ImageFont
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.dml import MSO_LINE
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Emu, Pt
from lxml import etree

NAVY, TEAL, GREEN = "#1F3F6E", "#0E8584", "#8AA63C"
PALE_NAVY, PALE_TEAL, PALE_GREEN, PALE = "#E6ECF5", "#E1F2F1", "#EFF4DF", "#F4F6F8"
INK, MUTED, GRID, WHITE = "#1B2430", "#55606E", "#D5DAE0", "#FFFFFF"
PX = 7620                      # one canvas unit = 1/120 inch
FONT = {False: "LiberationSans-Regular.ttf", True: "LiberationSans-Bold.ttf"}
FONT_DIR = Path("/usr/share/fonts/truetype/liberation")

def width(text, size, bold=False):
    try: return ImageFont.truetype(str(FONT_DIR / FONT[bold]), size).getlength(text)
    except OSError: return 0.52 * size * len(text)

def wrap(text, size, bold, w):
    out = []
    for para in text.split("\n"):
        line = ""
        for word in para.split(" "):
            t = f"{line} {word}".strip()
            if line and width(t, size, bold) > w: out.append(line); line = word
            else: line = t
        out.append(line)
    return out

class Canvas:
    def __init__(self, name, title, desc, w=1600, h=900):
        self.name, self.title, self.w, self.h, self.svg = name, title, w, h, []
        self.desc = desc
        self.prs = Presentation(); self.prs.slide_width, self.prs.slide_height = Emu(w * PX), Emu(h * PX)
        self.sl = self.prs.slides.add_slide(self.prs.slide_layouts[6]); self.warn = []

    def box(self, x, y, w, h, fill=WHITE, line=None, lw=2, text="", size=26, bold=False, color=INK, align="center", valign="middle", round_=0, pad=14):
        r = f' rx="{round_}"' if round_ else ""
        st = f' stroke="{line}" stroke-width="{lw}"' if line else ""
        self.svg.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}"{r} fill="{fill}"{st}/>')
        s = self.sl.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if round_ else MSO_SHAPE.RECTANGLE, *(Emu(int(v * PX)) for v in (x, y, w, h)))
        if round_: s.adjustments[0] = min(0.5, round_ / min(w, h))
        s.fill.solid(); s.fill.fore_color.rgb = RGBColor.from_string(fill[1:]); s.shadow.inherit = False
        if line: s.line.color.rgb = RGBColor.from_string(line[1:]); s.line.width = Pt(lw * .6)
        else: s.line.fill.background()
        if text: self.text(x + pad, y, w - 2 * pad, text, size, bold, color, align, valign, h)

    def text(self, x, y, w, text, size=26, bold=False, color=INK, align="left", valign="top", h=None):
        lines = wrap(text, size, bold, w); lh = size * 1.2; H = h or lh * len(lines)
        if h and lh * len(lines) > h + 2: self.warn.append((text[:40], lh * len(lines), h))
        top = y + ((H - lh * len(lines)) / 2 if valign == "middle" else 0)
        ax, an = {"left": (x, "start"), "center": (x + w / 2, "middle"), "right": (x + w, "end")}[align]
        for i, l in enumerate(lines):
            self.svg.append(f'<text x="{ax:.1f}" y="{top + lh * i + size * .95:.1f}" font-size="{size}" text-anchor="{an}" fill="{color}"{" font-weight=" + chr(34) + "bold" + chr(34) if bold else ""}>{escape(l)}</text>')
        t = self.sl.shapes.add_textbox(*(Emu(int(v * PX)) for v in {'left': (x, y, w + 40, H), 'center': (x - 20, y, w + 40, H), 'right': (x - 40, y, w + 40, H)}[align])); f = t.text_frame
        f.margin_left = f.margin_right = f.margin_top = f.margin_bottom = 0; f.word_wrap = True
        f.vertical_anchor = MSO_ANCHOR.MIDDLE if valign == "middle" else MSO_ANCHOR.TOP
        for i, l in enumerate(lines):
            p = f.paragraphs[0] if i == 0 else f.add_paragraph()
            p.alignment = {"left": PP_ALIGN.LEFT, "center": PP_ALIGN.CENTER, "right": PP_ALIGN.RIGHT}[align]
            r = p.add_run(); r.text = l; r.font.size = Pt(size * .6); r.font.bold = bold; r.font.name = "Arial"; r.font.color.rgb = RGBColor.from_string(color[1:])

    def line(self, x1, y1, x2, y2, color=INK, lw=3, arrow=False, dash=False):
        self.svg.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="{lw}"' + (' stroke-dasharray="12 8"' if dash else "") + (f' marker-end="url(#a{color[1:]})"' if arrow else "") + "/>")
        c = self.sl.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, *(Emu(int(v * PX)) for v in (x1, y1, x2, y2)))
        c.line.color.rgb = RGBColor.from_string(color[1:]); c.line.width = Pt(lw * .6)
        if dash: c.line.dash_style = MSO_LINE.DASH
        if arrow: etree.SubElement(c.line._get_or_add_ln(), qn("a:tailEnd"), type="triangle", w="med", len="med")

    def dot(self, x, y, r, fill):
        self.svg.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{WHITE}" stroke-width="3"/>')
        s = self.sl.shapes.add_shape(MSO_SHAPE.OVAL, *(Emu(int(v * PX)) for v in (x - r, y - r, 2 * r, 2 * r)))
        s.fill.solid(); s.fill.fore_color.rgb = RGBColor.from_string(fill[1:]); s.line.color.rgb = RGBColor(255, 255, 255); s.shadow.inherit = False

    def save(self, folder):
        heads = "".join(f'<marker id="a{c[1:]}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="{c}"/></marker>' for c in (NAVY, TEAL, GREEN, INK, MUTED))
        (folder / f"{self.name}.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" font-family="Arial, Liberation Sans, sans-serif" role="img" aria-labelledby="t d"><title id="t">{escape(self.title)}</title><desc id="d">{escape(self.desc)}</desc><defs>{heads}</defs><rect width="{self.w}" height="{self.h}" fill="#FFFFFF"/>' + "\n".join(self.svg) + "</svg>")
        for e in self.sl.shapes._spTree.iter(qn('a:effectRef')): e.set('idx', '0')      # no theme shadows
        self.prs.core_properties.title = self.title; self.prs.core_properties.author = ""
        self.prs.core_properties.author = self.prs.core_properties.last_modified_by = "Abeer Saleh Alshammari"
        self.prs.save(folder / f"{self.name}.pptx")
        for w in self.warn: print("TEXT TOO TALL", self.name, w)
