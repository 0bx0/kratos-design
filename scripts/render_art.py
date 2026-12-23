"""Draw the titles, cover and figures used in the README.

    pip install fonttools pillow numpy
    python scripts/render_art.py

Akira Expanded and the supporting typefaces must be installed. Letters are
saved as outlines or pixels, so no font files are stored in this repo.
"""
import json
import os
from pathlib import Path

import numpy as np
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
COLORS = {
    key: color["hex"]
    for group in json.loads((ROOT / "palette.json").read_text(encoding="utf-8"))["groups"].values()
    for key, color in group["colors"].items()
}

FONT_DIRS = [
    Path(os.environ.get("LOCALAPPDATA", "")) / "Microsoft/Windows/Fonts",
    Path("C:/Windows/Fonts"),
    Path.home() / "Library/Fonts",
    Path.home() / ".local/share/fonts",
]
AKIRA = "Akira Expanded Demo.otf"
HAAS = "NeueHaasGrotDisp-55Roman-Trial.otf"
HIGHRISE = "HighriseFont-Bold-Demo.otf"

TITLES = {
    "principles": "PRINCIPLES",
    "logo": "LOGO",
    "colour": "COLOUR",
    "typography": "TYPOGRAPHY",
    "metal": "METAL",
    "layout": "LAYOUT",
    "imagery": "IMAGERY",
    "files": "FILES",
}

# Pairs that need tightening by eye, in thousandths of an em.
KERN = {"AY": -70, "YO": -40, "LA": 0, "TA": -60, "PA": -50, "AT": -60, "RY": -25, "TY": -10, "YP": -20, "LO": -15}


def font_path(name):
    for folder in FONT_DIRS:
        if (folder / name).exists():
            return folder / name
    raise SystemExit(f"Font not installed: {name}")


def outline(text, font_name, cap_height, tracking=0):
    """Return (svg path data, width) with the baseline at y=0 and capitals cap_height tall."""
    font = TTFont(font_path(font_name))
    glyphs, cmap, metrics = font.getGlyphSet(), font.getBestCmap(), font["hmtx"]
    em = font["head"].unitsPerEm
    scale = cap_height / font["OS/2"].sCapHeight
    x, parts = 0.0, []
    for i, char in enumerate(text):
        name = cmap[ord(char)]
        pen = SVGPathPen(glyphs, ntos=lambda v: f"{v:.2f}".rstrip("0").rstrip("."))
        glyphs[name].draw(TransformPen(pen, (scale, 0, 0, -scale, x, 0)))
        parts.append(pen.getCommands())
        x += (metrics[name][0] + (tracking + KERN.get(text[i:i + 2], 0)) * em / 1000) * scale
    return "".join(parts), x


def draw_akira(draw, xy, text, size, tracking, fill):
    """Draw text letter by letter with tracking and KERN applied. Returns the drawn width."""
    font = ImageFont.truetype(str(font_path(AKIRA)), size)
    x = xy[0] - font.getbbox(text[0])[0]
    for i, char in enumerate(text):
        if draw:
            draw.text((x, xy[1]), char, font=font, fill=fill, anchor="ls")
        last = x + font.getbbox(char, anchor="ls")[2]
        x += font.getlength(char) + (tracking + KERN.get(text[i:i + 2], 0)) * size / 1000
    return last - xy[0]


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def title(name, text):
    path, width = outline(text, AKIRA, 28, tracking=45)
    # Dark pages get the brushed steel heading from the guide; light pages get its dark counterpart.
    for theme, (top, bottom) in {"dark": ("#FFFFFF", "#999999"), "light": (COLORS["void"], COLORS["shade"])}.items():
        write(ASSETS / "titles" / f"{name}-{theme}.svg", (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{width:.0f}" height="34" viewBox="0 -32 {width:.0f} 34">'
            f'<defs><linearGradient id="s" gradientUnits="userSpaceOnUse" x1="0" y1="-30" x2="0" y2="0">'
            f'<stop stop-color="{top}"/><stop offset="1" stop-color="{bottom}"/></linearGradient></defs>'
            f'<path fill="url(#s)" d="{path}"/></svg>\n'))


def helmet_png(theme, height):
    image = Image.open(ASSETS / "logo" / "helmet.png").convert("RGBA")
    if theme == "light":
        pixels = np.array(image)
        white = pixels[..., 2] > 150
        pixels[white, :3] = (8, 8, 8)
        image = Image.fromarray(pixels)
    image.thumbnail((height, height), Image.LANCZOS)
    return image


def cover():
    """Steel plate, black Akira, black helmet. The crest is the only yellow."""
    width, height, scale = 1600, 620, 2
    w, h = width * scale, height * scale
    rng = np.random.default_rng(7)
    # Brushed steel: broad light falloff plus fine horizontal strokes.
    x = np.linspace(0, 1, w)
    tone = np.interp(x, [0, 0.3, 0.62, 1], [186, 214, 190, 150])[None, :].repeat(h, 0)
    strokes = rng.normal(0, 1, (h, w + 400))
    total = np.cumsum(strokes, axis=1)
    strokes = (total[:, 400:] - total[:, :-400]) / 20
    plate = np.clip(tone + strokes * 3.2 + rng.normal(0, 2.0, (h, w)), 0, 255).astype(np.uint8)
    image = Image.fromarray(plate).convert("RGB")
    draw = ImageDraw.Draw(image)
    ink = COLORS["void"]
    left = 64 * scale
    base = h - 60 * scale
    target = (width - 128) * scale
    size = int(1000 * target / draw_akira(None, (0, 0), "KRATOS", 1000, 12, ink))
    draw_akira(draw, (left, base), "KRATOS", size, 12, ink)
    draw_akira(draw, (left, base - int(size * 0.7) - 40 * scale), "PROJECT", 50 * scale, 40, ink)
    label = ImageFont.truetype(str(font_path(HAAS)), 30 * scale)
    draw.text((left, 54 * scale), "Design guide", font=label, fill=ink)
    draw.text((left, 92 * scale), "BITS Goa Mars rover team", font=label, fill=ink)
    helmet = helmet_png("light", 190 * scale)
    image.paste(helmet, (w - left - helmet.width, 54 * scale), helmet)
    image.resize((width, height), Image.LANCZOS).save(ASSETS / "cover.png", optimize=True)


def chrome():
    """The five steps from the guide: base, specular band, grain, specks, crop."""
    width, height, scale = 1600, 400, 2
    w, h = width * scale, height * scale
    face = ImageFont.truetype(str(font_path(AKIRA)), 100)
    box = face.getbbox("ARES")
    face = ImageFont.truetype(str(font_path(AKIRA)), int(100 * (w - 8) / (box[2] - box[0])))
    box = face.getbbox("ARES")
    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).text((4 - box[0], (h - box[3] - box[1]) // 2), "ARES", font=face, fill=255)
    yy, xx = np.mgrid[0:h, 0:w]
    t = ((xx + yy * 0.75) / w) % 1.3
    tone = np.interp(t, [0, .10, .20, .25, .36, .52, .66, .72, .86, 1.0, 1.15, 1.3],
                     [104, 142, 196, 214, 138, 88, 156, 212, 150, 94, 166, 108])
    rng = np.random.default_rng(11)
    grain = rng.normal(0, 1, (h // 2, w // 2)).repeat(2, 0).repeat(2, 1)
    rgb = np.repeat((tone + grain * 17)[..., None], 3, axis=2)
    specks = (rng.random((h // 2, w // 2)) > 0.9965).repeat(2, 0).repeat(2, 1) & (tone > 165)
    tints = np.array([(214, 70, 60), (60, 170, 200), (222, 178, 60)])
    pick = rng.integers(0, 3, (h // 2, w // 2)).repeat(2, 0).repeat(2, 1)
    rgb[specks] = tints[pick[specks]]
    image = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8)).convert("RGBA")
    image.putalpha(mask)
    image = image.resize((width, height), Image.LANCZOS)
    image.crop(image.getbbox()).save(ASSETS / "metal.png", optimize=True)


def specimens():
    for name, text, font, cap in (("akira", "MARK VII", AKIRA, 32), ("haas", "Our flagship rover", HAAS, 26), ("highrise", "2018", HIGHRISE, 40)):
        path, width = outline(text, font, cap, tracking=45 if font == AKIRA else 0)
        for theme, ink in {"dark": COLORS["bone"], "light": COLORS["void"]}.items():
            write(ASSETS / "type" / f"{name}-{theme}.svg", (
                f'<svg xmlns="http://www.w3.org/2000/svg" width="{width + 2:.0f}" height="58" viewBox="-1 -46 {width + 2:.0f} 58">'
                f'<path fill="{ink}" d="{path}"/></svg>\n'))


def layouts():
    """Plain diagrams of the three layouts described in the guide."""
    base, panel, photo, mid = COLORS["carbon"], COLORS["void"], COLORS["iron"], COLORS["chrome"]
    drawings = {
        "split-panel": f'<rect width="240" height="300" fill="{panel}"/><rect x="104" width="136" height="300" fill="{photo}"/>'
                       f'<rect x="16" y="196" width="150" height="30" fill="{mid}"/><rect x="16" y="234" width="112" height="30" fill="{mid}"/>',
        "edge-bar": f'<rect width="240" height="300" fill="{base}"/><rect x="226" width="14" height="300" fill="{COLORS["kratos-yellow"]}"/>'
                    f'<rect x="28" y="0" width="1" height="300" fill="{photo}"/><rect x="28" y="56" width="198" height="1" fill="{photo}"/>'
                    f'<rect x="44" y="24" width="56" height="16" fill="{mid}"/><rect x="44" y="120" width="150" height="34" fill="{mid}"/>',
        "info-bar": f'<rect width="240" height="300" fill="{photo}"/><rect y="252" width="240" height="48" fill="#000000"/>'
                    f'<rect x="16" y="270" width="84" height="12" fill="#FFFFFF"/><rect x="164" y="262" width="60" height="9" fill="{COLORS["hazard"]}"/>'
                    f'<rect x="164" y="278" width="60" height="9" fill="{COLORS["hazard"]}"/><rect x="16" y="24" width="190" height="46" fill="#FFFFFF"/>',
    }
    for name, body in drawings.items():
        write(ASSETS / "layout" / f"{name}.svg", f'<svg xmlns="http://www.w3.org/2000/svg" width="240" height="300" viewBox="0 0 240 300">{body}</svg>\n')


def main():
    cover()
    chrome()
    specimens()
    layouts()
    for name, text in TITLES.items():
        title(name, text)
    helmet_png("light", 1024).save(ASSETS / "logo" / "helmet-black.png", optimize=True)
    print("Art written to assets/")


if __name__ == "__main__":
    main()
