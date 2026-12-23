"""Generate palette.css and the README colour sheets from palette.json.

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


def palette_sheet():
    out = ["```text"]
    for group in PALETTE["groups"].values():
        out.append(f"{group['name'].upper()} {'—' * (75 - len(group['name']))}·")
        for c in group["colors"].values():
            out.append(f"{c['name'].upper():<15}{c['hex']}   {rgb_text(c['hex']):<20}{hsl_text(c['hex'])}")
        out.append("")
    return "\n".join(out[:-1] + ["```"])


def gradient_sheet():
    out = ["```text"]
    for g in PALETTE["gradients"].values():
        stops = "  →  ".join(f"{color} {at}%" for color, at in g["stops"])
        out.append(f"{g['name'].upper():<15}{stops}")
    return "\n".join(out + ["```"])


def fill(text, name, body):
    start, end = f"<!-- AUTOGEN:{name} START -->", f"<!-- AUTOGEN:{name} END -->"
    pattern = re.compile(re.escape(start) + ".*?" + re.escape(end), re.S)
    text, count = pattern.subn(lambda _: f"{start}\n{body}\n{end}", text)
    if count != 1:
        raise SystemExit(f"README.md needs exactly one {name} block, found {count}")
    return text


def outputs():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    readme = fill(readme, "PALETTE", palette_sheet())
    readme = fill(readme, "GRADIENTS", gradient_sheet())
    return {"README.md": readme, "palette.css": css()}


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
        (ROOT / name).write_text(files[name], encoding="utf-8", newline="\n")
    print(f"Wrote {len(stale)} of {len(files)} files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
