"""The Elit3D palette: one OKLCH table that every other script and every token file comes from.

Run it to write the token files under `tokens/` and to check the contrast of every role pair.
"""
import json
import math
import sys
from pathlib import Path

HUE = 144

GREEN_STEPS = {
    50: (0.97, 0.03),
    100: (0.94, 0.06),
    200: (0.89, 0.11),
    300: (0.835, 0.155),
    400: "#5FD45F",
    500: (0.68, 0.18),
    600: (0.57, 0.15),
    700: (0.47, 0.12),
    800: (0.37, 0.09),
    900: (0.28, 0.06),
    950: (0.21, 0.04),
}

NEUTRAL_STEPS = {
    0: (0.985, 0.004),
    50: (0.955, 0.006),
    100: (0.915, 0.008),
    200: (0.84, 0.01),
    300: (0.74, 0.012),
    400: (0.62, 0.012),
    500: (0.52, 0.012),
    600: (0.43, 0.012),
    700: (0.35, 0.012),
    800: (0.29, 0.011),
    850: (0.255, 0.010),
    900: (0.22, 0.009),
    950: (0.18, 0.008),
}

SEMANTIC_STEPS = {
    "danger": (0.68, 0.19, 25),
    "warning": (0.82, 0.16, 80),
    "info": (0.72, 0.13, 245),
    "danger-on-light": (0.52, 0.19, 25),
    "warning-on-light": (0.52, 0.16, 80),
    "info-on-light": (0.52, 0.13, 245),
}

ROLES = {
    "dark": {
        "background": "neutral.900",
        "surface": "neutral.850",
        "surface-raised": "neutral.800",
        "border": "neutral.700",
        "text": "neutral.50",
        "text-muted": "neutral.300",
        "accent": "green.400",
        "accent-hover": "green.300",
        "accent-text": "green.950",
        "link": "green.300",
        "focus": "green.400",
        "selection": "green.800",
        "danger": "semantic.danger",
        "warning": "semantic.warning",
        "info": "semantic.info",
        "success": "green.400",
    },
    "light": {
        "background": "neutral.0",
        "surface": "neutral.50",
        "surface-raised": "neutral.100",
        "border": "neutral.200",
        "text": "neutral.900",
        "text-muted": "neutral.600",
        "accent": "green.700",
        "accent-hover": "green.800",
        "accent-text": "neutral.0",
        "link": "green.700",
        "focus": "green.600",
        "selection": "green.100",
        "danger": "semantic.danger-on-light",
        "warning": "semantic.warning-on-light",
        "info": "semantic.info-on-light",
        "success": "green.700",
    },
}

TEXT_MIN = 4.5
UI_MIN = 3.0

TEXT_PAIRS = [
    ("text", "background"),
    ("text", "surface"),
    ("text", "surface-raised"),
    ("text", "selection"),
    ("text-muted", "background"),
    ("text-muted", "surface"),
    ("text-muted", "surface-raised"),
    ("accent-text", "accent"),
    ("accent-text", "accent-hover"),
    ("link", "background"),
    ("link", "surface"),
    ("danger", "background"),
    ("warning", "background"),
    ("info", "background"),
    ("success", "background"),
]

UI_PAIRS = [
    ("accent", "background"),
    ("accent", "surface"),
    ("focus", "background"),
    ("focus", "surface-raised"),
]

BRAND = Path(__file__).resolve().parent.parent
TOKENS = BRAND / "tokens"


def _linear_srgb(L, C, H):
    a = C * math.cos(math.radians(H))
    b = C * math.sin(math.radians(H))
    l_ = (L + 0.3963377774 * a + 0.2158037573 * b) ** 3
    m_ = (L - 0.1055613458 * a - 0.0638541728 * b) ** 3
    s_ = (L - 0.0894841775 * a - 1.2914855480 * b) ** 3
    return (
        4.0767416621 * l_ - 3.3077115913 * m_ + 0.2309699292 * s_,
        -1.2684380046 * l_ + 2.6097574011 * m_ - 0.3413193965 * s_,
        -0.0041960863 * l_ - 0.7034186147 * m_ + 1.7076147010 * s_,
    )


def _in_gamut(L, C, H):
    return all(0.0 <= v <= 1.0 for v in _linear_srgb(L, C, H))


def _encode(v):
    v = min(1.0, max(0.0, v))
    return 12.92 * v if v <= 0.0031308 else 1.055 * v ** (1 / 2.4) - 0.055


def oklch_hex(L, C, H):
    """sRGB hex of an OKLCH colour, with the chroma reduced until it fits in sRGB."""
    if not _in_gamut(L, C, H):
        lo, hi = 0.0, C
        while hi - lo > 1e-6:
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if _in_gamut(L, mid, H) else (lo, mid)
        C = lo
    return "#" + "".join(f"{round(_encode(v) * 255):02X}" for v in _linear_srgb(L, C, H))


def _ramp(steps, hue):
    return {k: v if isinstance(v, str) else oklch_hex(*v, hue) for k, v in steps.items()}


GREEN = _ramp(GREEN_STEPS, HUE)
NEUTRAL = _ramp(NEUTRAL_STEPS, HUE)
SEMANTIC = {k: oklch_hex(*v) for k, v in SEMANTIC_STEPS.items()}
GROUPS = {"green": GREEN, "neutral": NEUTRAL, "semantic": SEMANTIC}


def resolve(ref):
    """Hex of a palette reference such as `green.400` or `semantic.danger`."""
    group, key = ref.split(".", 1)
    return GROUPS[group][int(key) if group != "semantic" else key]


def role(theme, name):
    return resolve(ROLES[theme][name])


def rgb(hex_):
    return tuple(int(hex_[i:i + 2], 16) for i in (1, 3, 5))


def luminance(hex_):
    def channel(v):
        v /= 255
        return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (channel(v) for v in rgb(hex_))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def contrast_report():
    """Rows of (theme, foreground, background, ratio, minimum) for every checked pair."""
    rows = []
    for theme in ROLES:
        for pairs, minimum in ((TEXT_PAIRS, TEXT_MIN), (UI_PAIRS, UI_MIN)):
            for fg, bg in pairs:
                rows.append((theme, fg, bg, contrast(role(theme, fg), role(theme, bg)), minimum))
    return rows


def _token_value(hex_):
    return {"colorSpace": "srgb", "components": [round(v / 255, 4) for v in rgb(hex_)], "hex": hex_}


def tokens_json():
    color = {}
    for group, values in GROUPS.items():
        color[group] = {str(k): {"$type": "color", "$value": _token_value(v)} for k, v in values.items()}
    roles = {
        theme: {name: {"$type": "color", "$value": "{color." + ref + "}"} for name, ref in refs.items()}
        for theme, refs in ROLES.items()
    }
    return json.dumps({"color": color, "role": roles}, indent=2) + "\n"


def _css_var(ref):
    group, key = ref.split(".", 1)
    return f"var(--elit3d-{group}-{key})" if group != "semantic" else f"var(--elit3d-{key})"


def _css_roles(theme, indent):
    return "".join(f"{indent}--elit3d-{name}: {_css_var(ref)};\n" for name, ref in ROLES[theme].items())


def tokens_css():
    out = ":root {\n"
    for group, values in GROUPS.items():
        for k, v in values.items():
            out += f"  --elit3d-{k}: {v};\n" if group == "semantic" else f"  --elit3d-{group}-{k}: {v};\n"
    out += "\n" + _css_roles("dark", "  ") + "  color-scheme: dark;\n}\n\n"
    out += '[data-theme="light"] {\n' + _css_roles("light", "  ") + "  color-scheme: light;\n}\n\n"
    out += '@media (prefers-color-scheme: light) {\n  :root:not([data-theme="dark"]) {\n'
    out += _css_roles("light", "    ") + "    color-scheme: light;\n  }\n}\n"
    return out


def _godot_floats(hex_):
    return ", ".join(f"{v / 255:.6g}" for v in rgb(hex_)) + ", 1"


def palette_tres():
    colors = [v for values in GROUPS.values() for v in values.values()]
    return '[gd_resource type="ColorPalette" format=3]\n\n[resource]\ncolors = PackedColorArray(' + ", ".join(_godot_floats(c) for c in colors) + ")\n"


def _pascal(name):
    return "".join(p.capitalize() for p in str(name).split("-"))


def brand_colors_cs():
    lines = [
        "using Godot;",
        "",
        "namespace Elit3D.Brand;",
        "",
        "/// <summary>",
        "/// Elit3D brand colours: the green and neutral ramps, the semantic colours and the role colours of the dark and light themes.",
        "/// </summary>",
        "public static class BrandColors",
        "{",
    ]

    def const(name, hex_):
        lines.append(f"    public static readonly Color {name} = new(0x{hex_[1:]}FF);")

    for group, values in GROUPS.items():
        for k, v in values.items():
            const(_pascal(k) if group == "semantic" else f"{_pascal(group)}{k}", v)
        lines.append("")
    for theme, refs in ROLES.items():
        for name, ref in refs.items():
            group, key = ref.split(".", 1)
            source = _pascal(key) if group == "semantic" else f"{_pascal(group)}{key}"
            lines.append(f"    public static readonly Color {_pascal(theme)}{_pascal(name)} = {source};")
        lines.append("")
    lines[-1] = "}"
    return "\n".join(lines) + "\n"


def main():
    TOKENS.mkdir(parents=True, exist_ok=True)
    (TOKENS / "elit3d.tokens.json").write_text(tokens_json())
    (TOKENS / "elit3d.css").write_text(tokens_css())
    (TOKENS / "elit3d_palette.tres").write_text(palette_tres())
    (TOKENS / "BrandColors.cs").write_text(brand_colors_cs())

    for group, values in GROUPS.items():
        print(f"{group:9}" + "  ".join(f"{k} {v}" for k, v in values.items()))
    print()
    failed = 0
    print(f"{'theme':6} {'foreground':12} {'background':15} {'ratio':>6}  min")
    for theme, fg, bg, ratio, minimum in contrast_report():
        ok = ratio >= minimum
        failed += not ok
        print(f"{theme:6} {fg:12} {bg:15} {ratio:6.2f}  {minimum:.1f}{'' if ok else '  FAIL'}")
    if failed:
        sys.exit(f"{failed} pair(s) below the minimum contrast")


if __name__ == "__main__":
    main()
