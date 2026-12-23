"""Generate palette.css, the swatches and the README tables from palette.json.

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


def swatch(hex_code):
    # The grey stroke keeps black visible on GitHub dark and white visible on GitHub light.
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="46" height="46" viewBox="0 0 46 46">'
        f'<rect x="1" y="1" width="44" height="44" fill="{hex_code}" stroke="#555555" stroke-width="2"/></svg>\n'
    )


def gradient_swatch(gradient):
    stops = "".join(f'<stop offset="{at}%" stop-color="{color}"/>' for color, at in gradient["stops"])
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="360" height="46" viewBox="0 0 360 46">'
        f'<defs><linearGradient id="g">{stops}</linearGradient></defs>'
        '<rect x="1" y="1" width="358" height="44" fill="url(#g)" stroke="#555555" stroke-width="2"/></svg>\n'
    )


def palette_tables():
    out = []
    for i, group in enumerate(PALETTE["groups"].values()):
        out += [
            "<details open>" if i == 0 else "<details>",
            f"<summary><b>{group['name'].upper()}</b> &nbsp;//&nbsp; {group['about']}</summary>",
            "<table>",
            "\t<tr><th></th><th>Name</th><th>Hex</th><th>RGB</th><th>HSL</th><th>Role</th></tr>",
        ]
        for key, c in group["colors"].items():
            out.append(
                f'\t<tr><td><img src="assets/palette/{key}.svg" width="23" alt=""/></td><td>{c["name"]}</td>'
                f'<td><code>{c["hex"]}</code></td><td><code>{rgb_text(c["hex"])}</code></td>'
                f'<td><code>{hsl_text(c["hex"])}</code></td><td>{c["role"]}</td></tr>'
            )
        out += ["</table>", "</details>"]
    return "\n".join(out)


def gradient_table():
    out = ["<table>", "\t<tr><th></th><th>Name</th><th>Stops</th><th>Role</th></tr>"]
    for key, g in PALETTE["gradients"].items():
        stops = " ".join(f"<code>{color} {at}%</code>" for color, at in g["stops"])
        out.append(
            f'\t<tr><td><img src="assets/palette/gradient-{key}.svg" width="180" alt=""/></td>'
            f'<td>{g["name"]}</td><td>{stops}</td><td>{g["role"]}</td></tr>'
        )
    return "\n".join(out + ["</table>"])


def fill(text, name, body):
    start, end = f"<!-- AUTOGEN:{name} START -->", f"<!-- AUTOGEN:{name} END -->"
    pattern = re.compile(re.escape(start) + ".*?" + re.escape(end), re.S)
    text, count = pattern.subn(lambda _: f"{start}\n{body}\n{end}", text)
    if count != 1:
        raise SystemExit(f"README.md needs exactly one {name} block, found {count}")
    return text


def outputs():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    readme = fill(readme, "PALETTE", palette_tables())
    readme = fill(readme, "GRADIENTS", gradient_table())
    files = {"README.md": readme, "palette.css": css()}
    for group in PALETTE["groups"].values():
        for key, c in group["colors"].items():
            files[f"assets/palette/{key}.svg"] = swatch(c["hex"])
    for key, g in PALETTE["gradients"].items():
        files[f"assets/palette/gradient-{key}.svg"] = gradient_swatch(g)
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
