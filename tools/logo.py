"""Builds the Elit3D logo as plain SVG paths.

The logo is a small isometric tile map: a long floor strip, a ramp up to a long platform, and two ramps
down from the platform onto two single floor tiles. Every piece is a whole number of grid cells on an
isometric grid (edges at +/-30 degrees, ramps at 45 degrees in 3D, so 60 degrees on screen). Each cell
outline is projected to the screen and shrunk by half the gap on every side, so all gaps have the same
width on screen.

Each piece has a class (`platform`, `floor` or `ramp`) and every colour scheme gives each class a fill: a
hex colour, or a `(start, end)` pair for a linear gradient that runs down the slope on a ramp and from
the top corner to the bottom corner on a flat piece.
"""
import math
from pathlib import Path

from palette import GREEN

GAP = 4 / (8 * 3.7795276)
FILL = 0.88
SMALL_GAP = 0.40
SMALL_FILL = 0.96

SCHEMES = {
    "shaded": {"platform": GREEN[400], "floor": GREEN[400], "ramp": GREEN[600]},
    "shaded_on_light": {"platform": GREEN[500], "floor": GREEN[500], "ramp": GREEN[700]},
    "mono": {"platform": GREEN[400], "floor": GREEN[400], "ramp": GREEN[400]},
    "mono_on_light": {"platform": GREEN[600], "floor": GREEN[600], "ramp": GREEN[600]},
}

COS30 = math.sqrt(3) / 2


def _flat(x0, x1, y0, y1, z):
    return [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)]


def _ramp_y(x0, x1, y_low, y_high, z_low):
    return [(x0, y_low, z_low), (x1, y_low, z_low), (x1, y_high, z_low + 1), (x0, y_high, z_low + 1)]


def _ramp_x(x_high, x_low, y0, y1, z_low):
    return [(x_high, y0, z_low + 1), (x_low, y0, z_low), (x_low, y1, z_low), (x_high, y1, z_low + 1)]


CELLS = [
    ("floor", _flat(0, 3, 0, 1, 0)),
    ("ramp", _ramp_y(0, 1, 1, 2, 0)),
    ("platform", _flat(0, 1, 2, 5, 1)),
    ("ramp", _ramp_x(1, 2, 2, 3, 0)),
    ("floor", _flat(2, 3, 2, 3, 0)),
    ("ramp", _ramp_x(1, 2, 4, 5, 0)),
    ("floor", _flat(2, 3, 4, 5, 0)),
]


def project(x, y, z):
    """Screen position of a grid point, in cell units: x runs down to the right, y up to the right, z up."""
    return COS30 * (x + y), 0.5 * (x - y) - z


def _inset(poly, d):
    n = len(poly)
    area = sum(poly[i][0] * poly[(i + 1) % n][1] - poly[(i + 1) % n][0] * poly[i][1] for i in range(n))
    sign = 1 if area > 0 else -1
    lines = []
    for i in range(n):
        (ax, ay), (bx, by) = poly[i], poly[(i + 1) % n]
        dx, dy = bx - ax, by - ay
        length = math.hypot(dx, dy)
        lines.append(((ax - dy / length * sign * d, ay + dx / length * sign * d), (dx, dy)))
    out = []
    for i in range(n):
        (p, u), (q, v) = lines[i - 1], lines[i]
        t = ((q[0] - p[0]) * v[1] - (q[1] - p[1]) * v[0]) / (u[0] * v[1] - u[1] * v[0])
        out.append((p[0] + u[0] * t, p[1] + u[1] * t))
    return out


def _mean(points):
    return sum(p[0] for p in points) / len(points), sum(p[1] for p in points) / len(points)


def _slope(corners):
    """Screen points where the fill gradient of a piece starts and ends."""
    pts = [project(*c) for c in corners]
    zs = [c[2] for c in corners]
    if max(zs) > min(zs):
        top = [p for p, z in zip(pts, zs) if z == max(zs)]
        low = [p for p, z in zip(pts, zs) if z == min(zs)]
    else:
        ys = sorted(pts, key=lambda p: p[1])
        top, low = ys[:1], ys[-1:]
    return _mean(top), _mean(low)


def shapes(gap=GAP):
    """(class, polygon, gradient line) of every piece in screen cell units."""
    out = []
    for cls, corners in CELLS:
        poly = _inset([project(*c) for c in corners], gap / 2)
        out.append((cls, poly, _slope(corners)))
    return out


def bounds(gap=GAP):
    pts = [p for _, poly, _ in shapes(gap) for p in poly]
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    return min(xs), min(ys), max(xs), max(ys)


def _f(v):
    return f"{v:.2f}".rstrip("0").rstrip(".")


def placement(gap, box, fill):
    """(scale, x, y): pixels per cell and the screen position of grid point (0, 0, 0) for a logo placed in `box`."""
    x0, y0, x1, y1 = bounds(gap)
    bx, by, bw, bh = box
    s = bw * fill / (x1 - x0) if fill else bh / (y1 - y0)
    return s, bx + (bw - (x1 - x0) * s) / 2 - x0 * s, by + (bh - (y1 - y0) * s) / 2 - y0 * s


def paths(scheme="shaded", gap=GAP, box=(0, 0, 256, 256), fill=FILL, prefix="e3d"):
    """SVG defs and paths of the logo, scaled to `fill` of the width of `box` and centred in it.

    `box` is (x, y, width, height); with `fill=None` the logo fills the box height instead."""
    colors = SCHEMES[scheme]
    s, ox, oy = placement(gap, box, fill)
    tx = lambda p: (ox + p[0] * s, oy + p[1] * s)
    defs, body = "", ""
    for i, (cls, poly, (a, b)) in enumerate(shapes(gap)):
        paint = colors[cls]
        if isinstance(paint, tuple):
            (ax, ay), (bx2, by2) = tx(a), tx(b)
            gid = f"{prefix}-{i}"
            defs += (f'<linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="{_f(ax)}" y1="{_f(ay)}" x2="{_f(bx2)}" y2="{_f(by2)}">'
                     f'<stop offset="0" stop-color="{paint[0]}"/><stop offset="1" stop-color="{paint[1]}"/></linearGradient>')
            paint = f"url(#{gid})"
        d = "M" + "L".join(f"{_f(x)} {_f(y)}" for x, y in map(tx, poly)) + "Z"
        body += f'<path fill="{paint}" d="{d}"/>'
    return (f"<defs>{defs}</defs>" if defs else "") + body


def aspect(gap=GAP):
    """Width over height of the logo itself, without margins."""
    x0, y0, x1, y1 = bounds(gap)
    return (x1 - x0) / (y1 - y0)


def logo_svg(scheme="shaded", gap=GAP, fill=FILL, size=256):
    body = paths(scheme, gap, (0, 0, size, size), fill).replace("><", ">\n  <")
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 {size} {size}">\n  {body}\n</svg>\n'


FILES = {
    "elit3d_logo": ("shaded", GAP, FILL),
    "elit3d_logo_on_light": ("shaded_on_light", GAP, FILL),
    "elit3d_logo_mono": ("mono", GAP, FILL),
    "elit3d_logo_mono_on_light": ("mono_on_light", GAP, FILL),
    "elit3d_logo_small": ("shaded", SMALL_GAP, SMALL_FILL),
}


def main():
    out = Path(__file__).resolve().parent.parent / "logo"
    out.mkdir(parents=True, exist_ok=True)
    for name, (scheme, gap, fill) in FILES.items():
        (out / f"{name}.svg").write_text(logo_svg(scheme, gap, fill))
        print(out / f"{name}.svg")


if __name__ == "__main__":
    main()
