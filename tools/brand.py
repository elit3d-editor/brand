"""Generates the static brand assets: logo PNGs, lockups and social images."""
from PIL import Image

import logo as LOGO
from brandlib import (BRAND, NAME, TAGLINE_WEIGHT, THEMES, WORDMARK_WEIGHT, cap_height, iso_grid, logo, mark, mark_lattice, render, svg, tagline,
                      wordmark)

CAP = cap_height(WORDMARK_WEIGHT)
CAPT = cap_height(TAGLINE_WEIGHT)
SLUG = NAME.lower()
PNG_SIZES = (16, 32, 48, 64, 128, 256, 512, 1024)
SMALL_MAX = 32


def save(name, w, h, body, bg=None, transparent=False):
    p = BRAND / f"{name}.svg"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(svg(w, h, body, bg))
    render(p, w, h, BRAND / f"{name}.png", transparent)


def save_trimmed(name, w, h, body, pad=24):
    """Transparent image cropped to the drawn shapes with `pad` pixels on every side; (w, h) must contain them."""
    p = BRAND / f"{name}.svg"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(svg(w, h, body))
    png = BRAND / f"{name}.png"
    render(p, w, h, png, True)
    x0, y0, x1, y1 = Image.open(png).getchannel("A").getbbox()
    save(name, x1 - x0 + 2 * pad, y1 - y0 + 2 * pad, f'<g transform="translate({pad - x0} {pad - y0})">{body}</g>', transparent=True)


def lockup_horizontal(x, cy, h, theme, with_tagline=True):
    """Logo `h` tall on the left, name (and tagline) on the right, centred on `cy`. Returns (svg, width)."""
    th = THEMES[theme]
    sw = h * (0.62 if with_tagline else 0.74)
    st = sw * 0.30
    gap = sw * 0.30
    block = CAP * sw + (gap + CAPT * st if with_tagline else 0)
    base_w = cy - block / 2 + CAP * sw
    logo_svg, lw = mark(x, cy - h / 2, h, th["logo"])
    tx = x + lw + h * 0.30
    word, ww = wordmark(sw, tx, base_w, th["text"], accent=th["accent"])
    out = logo_svg + word
    tw = 0
    if with_tagline:
        tag, tw = tagline(st, tx + sw * 0.02, base_w + gap + CAPT * st, th["muted"])
        out += tag
    return out, tx - x + max(ww, tw)


def lockup_horizontal_centered(cx, cy, h, theme, with_tagline=True):
    _, w = lockup_horizontal(0, cy, h, theme, with_tagline)
    return lockup_horizontal(cx - w / 2, cy, h, theme, with_tagline)


def lockup_stacked(cx, top, h, theme, word_size, with_tagline=True):
    """Logo `h` tall centred on `cx`, name and tagline below it. Returns (svg, bottom)."""
    th = THEMES[theme]
    lw = h * LOGO.aspect()
    out, _ = mark(cx - lw / 2, top, h, th["logo"])
    base_w = top + h + word_size * 0.42 + CAP * word_size
    word, _ = wordmark(word_size, cx, base_w, th["text"], anchor="middle", accent=th["accent"])
    out += word
    bottom = base_w
    if with_tagline:
        st = word_size * 0.30
        bottom = base_w + word_size * 0.32 + CAPT * st
        tag, _ = tagline(st, cx, bottom, th["muted"], anchor="middle")
        out += tag
    return out, bottom


def grid_for(w, h, theme, lockup_x, cy, size):
    """Isometric grid on which the pieces of a horizontal lockup placed at (lockup_x, cy) sit."""
    cell, origin = mark_lattice(lockup_x, cy - size / 2, size)
    th = THEMES[theme]
    return iso_grid(w, h, cell, origin, th["grid"], th["grid_opacity"])


def banner(name, w, h, theme, size, cx=None, cy=None, with_tagline=True):
    cx = w / 2 if cx is None else cx
    cy = h / 2 if cy is None else cy
    _, lw = lockup_horizontal(0, cy, size, theme, with_tagline)
    x = cx - lw / 2
    body, _ = lockup_horizontal(x, cy, size, theme, with_tagline)
    save(name, w, h, grid_for(w, h, theme, x, cy, size) + body, THEMES[theme]["bg"])


def avatar(name, size, theme, fraction=0.80):
    th = THEMES[theme]
    lw = size * fraction
    lh = lw / LOGO.aspect()
    x, y = (size - lw) / 2, (size - lh) / 2
    cell, origin = mark_lattice(x, y, lh)
    body, _ = mark(x, y, lh, th["logo"])
    save(name, size, size, iso_grid(size, size, cell, origin, th["grid"], th["grid_opacity"]) + body, th["bg"])


def stacked_card(name, w, h, theme, logo_h, word_size):
    th = THEMES[theme]
    _, bottom = lockup_stacked(0, 0, logo_h, theme, word_size)
    top = (h - bottom) / 2
    body, _ = lockup_stacked(w / 2, top, logo_h, theme, word_size)
    cell, origin = mark_lattice(w / 2 - logo_h * LOGO.aspect() / 2, top, logo_h)
    save(name, w, h, iso_grid(w, h, cell, origin, th["grid"], th["grid_opacity"]) + body, th["bg"])


def logo_pngs():
    out = BRAND / "logo"
    out.mkdir(parents=True, exist_ok=True)
    tmp = out / "_tmp.svg"
    for s in PNG_SIZES:
        small = s <= SMALL_MAX
        tmp.write_text(svg(s, s, logo(0, 0, s, "shaded", *((LOGO.SMALL_GAP, LOGO.SMALL_FILL) if small else (LOGO.GAP, LOGO.FILL)))))
        render(tmp, s, s, out / f"{SLUG}_logo_{s}.png", True)
    for name in ("on_light", "mono", "mono_on_light"):
        scheme, gap, fill = LOGO.FILES[f"{SLUG}_logo_{name}"]
        tmp.write_text(svg(512, 512, logo(0, 0, 512, scheme, gap, fill)))
        render(tmp, 512, 512, out / f"{SLUG}_logo_{name}_512.png", True)
    tmp.unlink()
    images = [Image.open(out / f"{SLUG}_logo_{s}.png") for s in (16, 32, 48, 64, 128, 256)]
    images[-1].save(out / "favicon.ico", sizes=[im.size for im in images], append_images=images[:-1])


def lockups():
    for theme in ("dark", "light"):
        on = f"on_{theme}"
        body, w = lockup_horizontal(40, 140, 160, theme, False)
        save_trimmed(f"lockups/{SLUG}_horizontal_{on}", round(w + 80), 280, body)
        body, w = lockup_horizontal(40, 160, 200, theme, True)
        save_trimmed(f"lockups/{SLUG}_horizontal_tagline_{on}", round(w + 80), 320, body)
        body, bottom = lockup_stacked(400, 40, 240, theme, 120)
        save_trimmed(f"lockups/{SLUG}_stacked_{on}", 800, round(bottom + 80), body)
        word, ww = wordmark(160, 40, 40 + CAP * 160, THEMES[theme]["text"], accent=THEMES[theme]["accent"])
        save_trimmed(f"lockups/{SLUG}_wordmark_{on}", round(ww + 80), round(CAP * 160 + 120), word)


def social():
    banner("social/github_social_preview_1280x640", 1280, 640, "dark", 230)
    banner("social/github_readme_banner_dark_1280x320", 1280, 320, "dark", 150)
    banner("social/github_readme_banner_light_1280x320", 1280, 320, "light", 150)
    banner("social/itch_banner_1920x480", 1920, 480, "dark", 220)
    banner("social/vault_banner_1500x600", 1500, 600, "dark", 210)
    avatar("social/github_avatar_500", 500, "dark")
    stacked_card("social/itch_cover_630x500", 630, 500, "dark", 190, 80)


def main():
    logo_pngs()
    lockups()
    social()


if __name__ == "__main__":
    main()
