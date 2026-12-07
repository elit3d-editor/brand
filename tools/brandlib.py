"""Shared settings and helpers for the brand asset generators."""
import itertools
import math
import os
import shutil
import subprocess
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

import logo as LOGO
from palette import GREEN, role

NAME = "Elit3D"
ACCENT_CHARS = "3D"
TAGLINE = "3D tile map editor"

TOOLS = Path(__file__).resolve().parent
BRAND = TOOLS.parent
FONT = str(TOOLS / "fonts" / "oxanium_variable.ttf")
WORDMARK_WEIGHT = 700
TAGLINE_WEIGHT = 500
WORDMARK_TRACKING = 0.0
KERNING = {}

THEMES = {
    "dark": dict(bg=role("dark", "background"), text=role("dark", "text"), accent=GREEN[400], muted=role("dark", "text-muted"),
                 logo="shaded", grid=GREEN[400], grid_opacity=0.07),
    "light": dict(bg=role("light", "background"), text=role("light", "text"), accent=GREEN[700], muted=role("light", "text-muted"),
                  logo="shaded_on_light", grid=GREEN[700], grid_opacity=0.08),
}

_ids = itertools.count()


def chrome():
    exe = os.environ.get("CHROME") or shutil.which("chrome-headless-shell") or shutil.which("google-chrome") or shutil.which("chromium")
    if not exe:
        raise SystemExit("Set CHROME to a headless Chrome or chrome-headless-shell binary.")
    return exe


def render(svg_file, w, h, png, transparent=False):
    args = [chrome(), "--headless", "--no-sandbox", "--disable-gpu", "--hide-scrollbars", f"--screenshot={png}", f"--window-size={w},{h}"]
    if transparent:
        args.append("--default-background-color=00000000")
    subprocess.run(args + [Path(svg_file).resolve().as_uri()], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)


def svg(w, h, body, bg=None):
    rect = f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{rect}{body}</svg>'


def logo(x, y, size, scheme="shaded", gap=LOGO.GAP, fill=LOGO.FILL):
    """The square logo (with its margins) with the top left corner at (x, y)."""
    return LOGO.paths(scheme, gap, (x, y, size, size), fill, prefix=f"e3d{next(_ids)}")


def mark(x, y, height, scheme="shaded", gap=LOGO.GAP):
    """The logo without margins, `height` tall with the top left corner at (x, y). Returns (svg, width)."""
    w = height * LOGO.aspect(gap)
    return LOGO.paths(scheme, gap, (x, y, w, height), fill=None, prefix=f"e3d{next(_ids)}"), w


def iso_grid(w, h, cell, origin, color, opacity):
    """Isometric grid lines (+/-30 degrees) for tiles with `cell` long edges, with a tile corner at `origin`."""
    t = math.tan(math.radians(30))
    ox, oy = origin
    lines = []
    for sign in (1, -1):
        c0 = oy - sign * t * ox
        lo = min(-sign * t * x for x in (0, w))
        hi = max(h - sign * t * x for x in (0, w))
        for k in range(math.floor((lo - c0) / cell), math.ceil((hi - c0) / cell) + 1):
            c = c0 + k * cell
            lines.append(f'M0 {c:.2f}L{w} {c + sign * t * w:.2f}')
    return f'<path d="{"".join(lines)}" stroke="{color}" stroke-width="1" opacity="{opacity}" fill="none"/>'


def mark_lattice(x, y, height, gap=LOGO.GAP):
    """(cell, origin) of the grid the pieces of `mark(x, y, height)` sit on."""
    s, ox, oy = LOGO.placement(gap, (x, y, height * LOGO.aspect(gap), height), None)
    return s, (ox, oy)


_fonts = {}


def _font(weight):
    if weight not in _fonts:
        f = TTFont(FONT)
        if "fvar" in f:
            f = instancer.instantiateVariableFont(f, {"wght": weight})
        _fonts[weight] = f
    return _fonts[weight]


def cap_height(weight):
    f = _font(weight)
    return getattr(f["OS/2"], "sCapHeight", 0.7 * f["head"].unitsPerEm) / f["head"].unitsPerEm


def _layout(weight, value, size, x, y, tracking, colors):
    f = _font(weight)
    gs = f.getGlyphSet()
    cmap = f.getBestCmap()
    upm = f["head"].unitsPerEm
    s = size / upm
    cx = 0.0
    parts = []
    for i, ch in enumerate(value):
        gname = cmap[ord(ch)]
        pen = SVGPathPen(gs)
        gs[gname].draw(TransformPen(pen, (s, 0, 0, -s, x + cx * s, y)))
        parts.append(((colors or {}).get(i), pen.getCommands()))
        cx += f["hmtx"][gname][0] + tracking * upm
        if i + 1 < len(value):
            cx += KERNING.get(value[i:i + 2], 0) * upm
    return parts, (cx - tracking * upm) * s


def text(weight, value, size, x, y, color, tracking=0.0, anchor="start", colors=None):
    """Text as SVG paths (no font needed to view it). Returns (svg, width); y is the baseline.

    `colors` maps a character index to the fill used for that character instead of `color`."""
    _, w = _layout(weight, value, size, 0, 0, tracking, colors)
    if anchor == "middle":
        x -= w / 2
    elif anchor == "end":
        x -= w
    parts, w = _layout(weight, value, size, x, y, tracking, colors)
    out = f'<path fill="{color}" d="{" ".join(d for c, d in parts if c is None)}"/>'
    for fill in dict.fromkeys(c for c, _ in parts if c is not None):
        out += f'<path fill="{fill}" d="{" ".join(d for c, d in parts if c == fill)}"/>'
    return out, w


def wordmark(size, x, y, color, anchor="start", accent=GREEN[400]):
    """The name with the trailing "3D" in `accent`."""
    start = NAME.rindex(ACCENT_CHARS)
    colors = {i: accent for i in range(start, start + len(ACCENT_CHARS))}
    return text(WORDMARK_WEIGHT, NAME, size, x, y, color, WORDMARK_TRACKING, anchor, colors)


def tagline(size, x, y, color, anchor="start"):
    return text(TAGLINE_WEIGHT, TAGLINE, size, x, y, color, 0.0, anchor)
