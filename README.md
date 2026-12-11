# Elit3D brand

![Elit3D](social/github_readme_banner_dark_1280x320.png)

Logo, lockups, social images, palette and type of [Elit3D](https://github.com/elit3d-editor), an open-source 3D tile map editor built with Godot, plus the scripts that generate them. Everything here is generated: change the scripts, not the images.

## Logo

A small isometric tile map: a long floor strip, a ramp up to a long platform, and two ramps down from the platform onto two single floor tiles. Every piece is a whole number of cells on an isometric grid (edges at 30 degrees, ramps at 45 degrees in 3D, so 60 degrees on screen). Each cell outline is projected to the screen and shrunk by half the gap on every side, so all gaps have the same width. With the default gap this reproduces the original Inkscape drawing to a few thousandths of a cell.

The pieces come in three classes, and each colour scheme gives each class a fill:

| Scheme | Platform | Floors | Ramps | Use |
|---|---|---|---|---|
| `shaded` | green 400 | green 400 | green 600 | Default, dark backgrounds |
| `shaded_on_light` | green 500 | green 500 | green 700 | Light backgrounds |
| `mono` | green 400 | green 400 | green 400 | One colour |
| `mono_on_light` | green 600 | green 600 | green 600 | One colour on light backgrounds |

A fill can also be a `(start, end)` pair of colours, which becomes a linear gradient down the slope of a ramp (or from its top corner to its bottom corner on a flat piece). The square SVGs centre the logo and make it 88% of the width. At 16 and 32 px the normal gaps disappear, so those PNGs and the matching frames of `favicon.ico` use a small-size variant with wider gaps (0.40 of a cell instead of 0.13) that fills 96% of the width.

## Colours

One OKLCH table in `tools/palette.py` (hue 144) produces every colour. Green 400 is pinned to `#5FD45F`, the original logo green; the other steps come from their lightness and chroma, with the chroma reduced if a colour falls outside sRGB.

| Step | Green | Neutral |
|---|---|---|
| 0 |  | `#F8FBF8` |
| 50 | `#EAFBE9` | `#EEF1EE` |
| 100 | `#D4F6D2` | `#E0E4E0` |
| 200 | `#AEEEAC` | `#C7CCC6` |
| 300 | `#86E386` | `#A6ADA6` |
| 400 | `#5FD45F` | `#828882` |
| 500 | `#42B347` | `#656B65` |
| 600 | `#338D37` | `#4C524C` |
| 700 | `#286B2A` | `#373C37` |
| 800 | `#1C4B1E` | `#282D28` |
| 850 |  | `#202420` |
| 900 | `#143015` | `#181C18` |
| 950 | `#0C1D0C` | `#10130F` |

Semantic colours: danger `#F75D59`, warning `#FAB72A`, info `#56ACF0` and success (green 400) for dark backgrounds, and darker versions with the same hue for light backgrounds: `#BE222A`, `#896100`, `#036EAE` and green 700.

### Roles

The editor and the website use role colours, not ramp steps. The dark theme is the editor theme and the website default; the light theme is for the website. The editor chrome stays neutral: green is only for the accent, selection, focus and the active tool.

| Role | Dark | Light |
|---|---|---|
| `background` | neutral 900 `#181C18` | neutral 0 `#F8FBF8` |
| `surface` | neutral 850 `#202420` | neutral 50 `#EEF1EE` |
| `surface-raised` | neutral 800 `#282D28` | neutral 100 `#E0E4E0` |
| `border` | neutral 700 `#373C37` | neutral 200 `#C7CCC6` |
| `text` | neutral 50 `#EEF1EE` | neutral 900 `#181C18` |
| `text-muted` | neutral 300 `#A6ADA6` | neutral 600 `#4C524C` |
| `accent` | green 400 `#5FD45F` | green 700 `#286B2A` |
| `accent-hover` | green 300 `#86E386` | green 800 `#1C4B1E` |
| `accent-text` (text on an accent fill) | green 950 `#0C1D0C` | neutral 0 `#F8FBF8` |
| `link` | green 300 `#86E386` | green 700 `#286B2A` |
| `focus` (focus ring) | green 400 `#5FD45F` | green 600 `#338D37` |
| `selection` | green 800 `#1C4B1E` | green 100 `#D4F6D2` |
| `danger` | `#F75D59` | `#BE222A` |
| `warning` | `#FAB72A` | `#896100` |
| `info` | `#56ACF0` | `#036EAE` |
| `success` | green 400 `#5FD45F` | green 700 `#286B2A` |

`palette.py` checks the contrast of every pair below and fails if a text pair drops under 4.5:1 or a UI pair under 3:1 (WCAG 2 ratios).

| Pair | Minimum | Dark | Light |
|---|---|---|---|
| `text` on `background` | 4.5 | 15.15 | 16.54 |
| `text` on `surface` | 4.5 | 13.83 | 15.15 |
| `text` on `surface-raised` | 4.5 | 12.33 | 13.42 |
| `text` on `selection` | 4.5 | 8.89 | 14.70 |
| `text-muted` on `background` | 4.5 | 7.51 | 7.69 |
| `text-muted` on `surface` | 4.5 | 6.86 | 7.05 |
| `text-muted` on `surface-raised` | 4.5 | 6.12 | 6.24 |
| `accent-text` on `accent` | 4.5 | 9.25 | 6.24 |
| `accent-text` on `accent-hover` | 4.5 | 11.15 | 9.71 |
| `link` on `background` | 4.5 | 10.96 | 6.24 |
| `link` on `surface` | 4.5 | 10.00 | 5.72 |
| `danger` on `background` | 4.5 | 5.47 | 5.84 |
| `warning` on `background` | 4.5 | 9.75 | 5.34 |
| `info` on `background` | 4.5 | 7.02 | 5.24 |
| `success` on `background` | 4.5 | 9.09 | 6.24 |
| `accent` on `background` | 3.0 | 9.09 | 6.24 |
| `accent` on `surface` | 3.0 | 8.29 | 5.72 |
| `focus` on `background` | 3.0 | 9.09 | 4.02 |
| `focus` on `surface-raised` | 3.0 | 7.40 | 3.26 |

## Type

[Oxanium](https://github.com/sevmeyer/oxanium) (SIL Open Font License 1.1, see `tools/fonts/ofl.txt`), the variable font from the Google Fonts repository: weight 700 for the name and 500 for the tagline. The name is written **Elit3D**, with "Elit" in the text colour and "3D" in green (green 400 on dark backgrounds, green 700 on light ones). The tagline is "3D tile map editor". All text is converted to paths, so the SVGs render the same without the font installed.

## Files

| Folder | Contents |
|---|---|
| `logo/` | Logo SVGs (`shaded`, `on_light`, `mono`, `mono_on_light` and the `small` variant), transparent PNGs of the shaded logo from 16 to 1024 px, 512 px PNGs of the other schemes, `favicon.ico` |
| `lockups/` | Logo with the name: horizontal (with and without tagline), stacked and name only, for dark (`on_dark`) and light (`on_light`) backgrounds, transparent and cropped with an equal margin |
| `social/` | GitHub social preview (1280x640) and README banners (1280x320, dark and light), GitHub org avatar (500), itch.io cover (630x500) and banner (1920x480), Obsidian vault banner (1500x600). The background grid is the isometric grid of the logo, so its lines run through the gaps between the pieces. |
| `splash/` | Editor boot splash (3840x2160): logo, name, tagline and "Powered by" with the Godot logo, on the dark background. Set `application/boot_splash/bg_color` to `#181C18` (dark `background`) in the editor project so the window matches the image while it loads. |
| `tokens/` | The palette as W3C design tokens (`elit3d.tokens.json`), CSS custom properties (`elit3d.css`, dark by default, light under `[data-theme="light"]` and `prefers-color-scheme: light`), a Godot `ColorPalette` resource (`elit3d_palette.tres`) and a C# class with `Godot.Color` constants (`BrandColors.cs`, namespace `Elit3D.Brand`) |
| `tools/` | The generators, the Oxanium font and the official Godot logo (`tools/godot/`) |

## Regenerating

Requirements: Python 3.10+, the packages in `tools/requirements.txt` and a headless Chrome (`chrome-headless-shell`, Chrome or Chromium), which renders the SVGs to PNG.

```sh
cd tools
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
export CHROME=/path/to/chrome-headless-shell
.venv/bin/python palette.py  # tokens/ and the contrast check
.venv/bin/python logo.py     # logo SVGs
.venv/bin/python brand.py    # logo PNGs, favicon, lockups, social images (a few seconds)
.venv/bin/python splash.py   # boot splash
```

Commit the regenerated files: CI regenerates `tokens/` and the logo SVGs and fails if they differ from the committed ones (the PNGs are not checked, their bytes change between Chrome versions).

## Syncing the repositories that use the brand

`sync.yml` lists each repository that uses brand files and where each file goes. A push to `main` that changes `logo/`, `lockups/`, `social/`, `splash/`, `tokens/` or `sync.yml` (or a manual run of the **Sync consumers** workflow) copies those files into each repository and opens or updates a pull request from the branch `chore/brand-sync` there, so its own CI runs before the change lands. When a repository already matches, nothing is opened and a stale sync pull request is closed.

The workflow authenticates as a GitHub App installed on every consumer: its id goes in the repository variable `BRAND_SYNC_APP_ID` and its private key in the secret `BRAND_SYNC_PRIVATE_KEY`. The App needs read and write access to contents and pull requests. To add a consumer, add it to `sync.yml` and give the App access to that repository.

| To change | Edit |
|---|---|
| Name or tagline | `NAME`, `ACCENT_CHARS` and `TAGLINE` in `tools/brandlib.py`. File names follow the name in lower case. |
| Palette | The OKLCH tables at the top of `tools/palette.py` (`GREEN_STEPS`, `NEUTRAL_STEPS`, `SEMANTIC_STEPS`) |
| Role colours | `ROLES` in `tools/palette.py`, and the checked pairs in `TEXT_PAIRS` and `UI_PAIRS` |
| Logo colours, gradients | `SCHEMES` at the top of `tools/logo.py` (a hex colour or a `(start, end)` gradient per class) |
| Logo shape | `CELLS` in `tools/logo.py` (pieces in grid cells) |
| Gap, small-size variant, margins | `GAP`, `SMALL_GAP`, `FILL` and `SMALL_FILL` in `tools/logo.py`; the largest size that uses the small variant is `SMALL_MAX` in `tools/brand.py` |
| Font | `FONT` and the two weights in `tools/brandlib.py` |
| Colours of the name, tagline and backgrounds | `THEMES` in `tools/brandlib.py` (they read the palette) |
| Sizes and layouts | `main()` and the functions it calls in `tools/brand.py` |
| Splash layout | Constants at the top of `tools/splash.py` |

## Licence

The brand assets (logo, lockups, social images, splash and palette) have no licence: all rights reserved. The editor code has its own licence in its repository. Oxanium is under the SIL Open Font License 1.1 (`tools/fonts/ofl.txt`). The Godot logo in the splash and in `tools/godot/` is by Andrea Calabró, under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) (`tools/godot/LICENSE.txt`); on the dark splash its text is recoloured to light grey so it stays readable.
