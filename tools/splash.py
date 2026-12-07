"""Generates the editor boot splash: logo, name, tagline and "Powered by Godot" on the dark background."""
import tempfile
from pathlib import Path

from PIL import Image

import logo as LOGO
from brandlib import (BRAND, NAME, TAGLINE_WEIGHT, THEMES, TOOLS, WORDMARK_WEIGHT, cap_height, mark, render, svg, tagline, text,
                      wordmark)

W, H = 3840, 2160
LOGO_HEIGHT = 560
WORD_SIZE = 280
TAGLINE_SIZE = 96
LABEL = "Powered by"
LABEL_SIZE = 46
POWERED_GAP = 300
GODOT_WIDTH = 400

GODOT_LOGO = TOOLS / "godot" / "logo.svg"
GODOT_TEXT = "#414042"
GODOT_SUBTITLE = "#6d6e71"


def godot_logo(theme):
    """The official Godot logo with its text recoloured for the theme, and its drawn box (x0, y0, x1, y1) in the 1024 wide original."""
    th = THEMES[theme]
    src = GODOT_LOGO.read_text()
    inner = src[src.index(">") + 1:src.rindex("</svg>")]
    if theme == "dark":
        inner = inner.replace(f'<path fill="{GODOT_TEXT}"', f'<path fill="{th["text"]}"', 1).replace(f'fill="{GODOT_SUBTITLE}"', f'fill="{th["muted"]}"')
    with tempfile.TemporaryDirectory() as tmp:
        probe = Path(tmp) / "godot.svg"
        probe.write_text(src)
        render(probe, 1024, 414, Path(tmp) / "godot.png", True)
        box = Image.open(Path(tmp) / "godot.png").getchannel("A").getbbox()
    return inner, box


def powered_by(theme, cx, label_base, width):
    """"Powered by" with its baseline at `label_base` and the Godot logo `width` wide below it. Returns (svg, bottom)."""
    th = THEMES[theme]
    inner, (x0, y0, x1, y1) = godot_logo(theme)
    s = width / (x1 - x0)
    top = label_base + LABEL_SIZE * 0.55
    logo_svg = f'<g transform="translate({cx - width / 2 - x0 * s:.2f} {top - y0 * s:.2f}) scale({s:.5f})">{inner}</g>'
    label, _ = text(TAGLINE_WEIGHT, LABEL, LABEL_SIZE, cx, label_base, th["muted"], anchor="middle")
    return label + logo_svg, top + (y1 - y0) * s


def splash(theme="dark"):
    """The whole stack (logo, name, tagline, "Powered by Godot") centred vertically."""
    th = THEMES[theme]
    cx = W / 2

    def layout(top):
        lw = LOGO_HEIGHT * LOGO.aspect()
        body, _ = mark(cx - lw / 2, top, LOGO_HEIGHT, th["logo"])
        base_w = top + LOGO_HEIGHT + WORD_SIZE * 0.45 + cap_height(WORDMARK_WEIGHT) * WORD_SIZE
        word, _ = wordmark(WORD_SIZE, cx, base_w, th["text"], anchor="middle", accent=th["accent"])
        base_t = base_w + WORD_SIZE * 0.30 + cap_height(TAGLINE_WEIGHT) * TAGLINE_SIZE
        tag, _ = tagline(TAGLINE_SIZE, cx, base_t, th["muted"], anchor="middle")
        godot, bottom = powered_by(theme, cx, base_t + POWERED_GAP + cap_height(TAGLINE_WEIGHT) * LABEL_SIZE, GODOT_WIDTH)
        return body + word + tag + godot, bottom

    _, bottom = layout(0)
    return svg(W, H, layout((H - bottom) / 2)[0], th["bg"])


def main():
    out = BRAND / "splash"
    out.mkdir(parents=True, exist_ok=True)
    name = f"{NAME.lower()}_splash_{W}x{H}"
    (out / f"{name}.svg").write_text(splash())
    render(out / f"{name}.svg", W, H, out / f"{name}.png")
    print(out / f"{name}.png", "bg_color", THEMES["dark"]["bg"])


if __name__ == "__main__":
    main()
