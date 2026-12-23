"""Generate palette.css, docs/palette.md, the colour chips and the README chip tables from palette.json.

    python scripts/build.py           write everything
    python scripts/build.py --check   exit 1 if anything is out of date

Standard library only.
"""
import colorsys
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PALETTE = json.loads((ROOT / "palette.json").read_text(encoding="utf-8"))

# Colours shown in the README. Everything else is in docs/palette.md.
CORE = [["void", "carbon", "gunmetal", "iron"], ["label", "body", "chrome", "bone"]]
YELLOWS = [["molten", "kratos-yellow", "hazard", "crest"]]


def rgb(hex_code):
    return tuple(int(hex_code[i:i + 2], 16) for i in (1, 3, 5))


def rgb_text(hex_code):
    return "rgb({}, {}, {})".format(*rgb(hex_code))


def hsl_text(hex_code):
    h, l, s = colorsys.rgb_to_hls(*(c / 255 for c in rgb(hex_code)))
    return f"hsl({round(h * 360)}, {round(s * 100)}%, {round(l * 100)}%)"


def gradient_css(gradient):
    stops = ", ".join(f"{color} {at}%" for color, at in gradient["stops"])
    return f"linear-gradient({gradient['angle']}deg, {stops})"


def css():
    out = ["/* Generated from palette.json by scripts/build.py. Do not edit. */", ":root {"]
    for group in PALETTE["groups"].values():
        out.append(f"  /* {group['name']} */")
        out += [f"  --kratos-{key.removeprefix('kratos-')}: {c['hex']};" for key, c in group["colors"].items()]
        out.append("")
    out.append("  /* Overlays */")
    out += [f"  --kratos-{key}: {o['value']};" for key, o in PALETTE["overlays"].items()]
    out += ["", "  /* Gradients */"]
    out += [f"  --kratos-gradient-{key}: {gradient_css(g)};" for key, g in PALETTE["gradients"].items()]
    return "\n".join(out + ["}", ""])


def chip_svg(fill):
    """A flat colour chip. The grey edge keeps black and white visible on any page."""
    if isinstance(fill, dict):
        stops = "".join(f'<stop offset="{at}%" stop-color="{color}"/>' for color, at in fill["stops"])
        defs, paint = f'<defs><linearGradient id="g">{stops}</linearGradient></defs>', "url(#g)"
    else:
        defs, paint = "", fill
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="400" height="180" viewBox="0 0 400 180">{defs}'
            f'<rect x="1" y="1" width="398" height="178" fill="{paint}" stroke="#808080" stroke-opacity=".5" stroke-width="2"/></svg>\n')


def all_colors():
    return {key: color for group in PALETTE["groups"].values() for key, color in group["colors"].items()}


def chip_cell(key, folder="assets/chips"):
    color = all_colors()[key]
    return (f'\t\t<td width="25%" valign="top"><img src="{folder}/{key}.svg" width="100%" alt=""/><br/>'
            f'<b>{color["name"]}</b><br/><code>{color["hex"]}</code><br/><sub>{color["role"]}</sub></td>')


def chips(rows):
    out = ["<table>"]
    for row in rows:
        out += ["\t<tr>", *(chip_cell(key) for key in row), "\t</tr>"]
    return "\n".join(out + ["</table>"])


def palette_doc():
    out = ["<!-- Generated from palette.json by scripts/build.py. Do not edit. -->", "# Full palette", "",
           "Every colour and gradient, with values to copy. Usage rules are in the [style guide](style-guide.md#3-colour).", ""]
    for group in PALETTE["groups"].values():
        out += [f"## {group['name']}", "", group["about"], "", "| | Name | Hex | RGB | HSL | Use |", "|---|---|---|---|---|---|"]
        for key, c in group["colors"].items():
            out.append(f'| <img src="../assets/chips/{key}.svg" width="60" alt=""/> | {c["name"]} | `{c["hex"]}` '
                       f'| `{rgb_text(c["hex"])}` | `{hsl_text(c["hex"])}` | {c["role"]} |')
        out.append("")
    out += ["## Gradients", "", "All three run left to right.", "", "| | Name | Stops | Use |", "|---|---|---|---|"]
    for key, g in PALETTE["gradients"].items():
        stops = ", ".join(f"`{color}` {at}%" for color, at in g["stops"])
        out.append(f'| <img src="../assets/chips/gradient-{key}.svg" width="120" alt=""/> | {g["name"]} | {stops} | {g["role"]} |')
    return "\n".join(out) + "\n"


def fill(text, name, body):
    start, end = f"<!-- AUTOGEN:{name} START -->", f"<!-- AUTOGEN:{name} END -->"
    pattern = re.compile(re.escape(start) + ".*?" + re.escape(end), re.S)
    text, count = pattern.subn(lambda _: f"{start}\n{body}\n{end}", text)
    if count != 1:
        raise SystemExit(f"README.md needs exactly one {name} block, found {count}")
    return text


def outputs():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    readme = fill(readme, "CORE", chips(CORE))
    readme = fill(readme, "YELLOWS", chips(YELLOWS))
    files = {"README.md": readme, "palette.css": css(), "docs/palette.md": palette_doc()}
    files |= {f"assets/chips/{key}.svg": chip_svg(color["hex"]) for key, color in all_colors().items()}
    files |= {f"assets/chips/gradient-{key}.svg": chip_svg(g) for key, g in PALETTE["gradients"].items()}
    return files


def main():
    files = outputs()
    stale = [
        name for name, text in files.items()
        if not (ROOT / name).exists() or (ROOT / name).read_text(encoding="utf-8") != text
    ]
    if "--check" in sys.argv:
        print("Out of date: " + ", ".join(stale) if stale else f"{len(files)} files up to date")
        return 1 if stale else 0
    for name in stale:
        (ROOT / name).parent.mkdir(parents=True, exist_ok=True)
        (ROOT / name).write_text(files[name], encoding="utf-8", newline="\n")
    print(f"Wrote {len(stale)} of {len(files)} files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
