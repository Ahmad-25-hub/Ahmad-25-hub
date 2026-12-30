"""Small helpers shared by the profile artwork: text as outlines, SVG wrapper, palette."""
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

HERE = Path(__file__).parent
ASSETS = HERE.parent / "assets"
INK, INK2, BONE, MUTE, LINE, ACCENT = "#0a0a0b", "#141416", "#ece8e1", "#9a958d", "#2b2a2a", "#ff5a1f"


class Font:
    """Text is written as paths: images on GitHub cannot load web fonts."""

    def __init__(self, file, wght=None):
        self.tt = TTFont(HERE / "fonts" / file)
        self.gs = self.tt.getGlyphSet(location={"wght": wght} if wght else None)
        self.cmap = self.tt.getBestCmap()

    def has(self, ch):
        return ord(ch) in self.cmap

    def adv(self, ch, size):
        return self.gs[self.cmap[ord(ch)]].width * size / 1000

    def width(self, s, size, track=0):
        return sum(self.adv(c, size) + track for c in s) - (track if s else 0)

    def d(self, s, size, x=0, y=0, anchor="start", track=0, nd=None):
        nd = nd if nd is not None else (1 if size > 40 else 2)
        w = self.width(s, size, track)
        x -= {"start": 0, "middle": w / 2, "end": w}[anchor]
        fmt = lambda v: ("%.*f" % (nd, v)).rstrip("0").rstrip(".") or "0"
        pen = SVGPathPen(self.gs, ntos=fmt)
        k = size / 1000
        for ch in s:
            self.gs[self.cmap[ord(ch)]].draw(TransformPen(pen, (k, 0, 0, -k, x, y)))
            x += self.adv(ch, size) + track
        return pen.getCommands().replace("-0 ", "0 ")


SANS, SANS5, SANS6 = Font("Geist.ttf", 400), Font("Geist.ttf", 500), Font("Geist.ttf", 600)
MONO, SERIF = Font("GeistMono.ttf", 450), Font("InstrumentSerif-Italic.ttf")


def t(s, x, y, size=15, font=SANS, fill=BONE, anchor="start", track=0, extra=""):
    return f'<path d="{font.d(s, size, x, y, anchor, track)}" fill="{fill}" {extra}/>'


def star(x, y, r):
    q = r * 0.16
    return f"M{x} {y-r}Q{x+q} {y-q} {x+r} {y}Q{x+q} {y+q} {x} {y+r}Q{x-q} {y+q} {x-r} {y}Q{x-q} {y-q} {x} {y-r}Z"


def arrow(x, y, s=9, color=BONE, w=1.6):
    """North-east arrow, baseline-aligned at (x, y)."""
    return f'<path d="M{x} {y}L{x+s} {y-s}M{x+s*.25} {y-s}H{x+s}V{y-s*.25}" fill="none" stroke="{color}" stroke-width="{w}"/>'


REDUCED = "@media (prefers-reduced-motion:reduce){*{animation-play-state:paused!important}.in{animation:none!important}.loop{animation:none!important}}"


def save(name, w, h, body, css="", title="", defs="", radius=10):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">'
           f"<title>{title}</title><style>{css}{REDUCED}</style>"
           f'<defs><clipPath id="frame"><rect width="{w}" height="{h}" rx="{radius}"/></clipPath>{defs}</defs>'
           f'<g clip-path="url(#frame)">{body}</g></svg>')
    ASSETS.mkdir(exist_ok=True)
    (ASSETS / name).write_text(svg, encoding="utf-8")
    print(f"{name:26s}{len(svg)/1024:7.0f} KB")
