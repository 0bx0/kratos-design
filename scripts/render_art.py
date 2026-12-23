"""Render the banner, headers, colour plates and footer to PNG.

    python scripts/render_art.py

Needs Microsoft Edge or Google Chrome, and Stretch Pro plus Neue Haas Grotesk
Display installed on this machine. The fonts are not part of this repo.
"""
import json
import os
import shutil
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

PALETTE = json.loads((ROOT / "palette.json").read_text(encoding="utf-8"))

HEADERS = {
    "philosophy": ("how should it feel?", "PHILOSOPHY"),
    "palette": ("what is it made of?", "PALETTE"),
    "gradients": ("where does the metal come from?", "GRADIENTS"),
    "usage": ("how do I use it?", "USAGE"),
    "docs": ("want the full rules?", "STYLE GUIDE"),
}

BASE = """
@font-face { font-family: Stretch; src: local("Stretch Pro"), local("StretchProRegular"); }
@font-face { font-family: Haas; font-weight: 300; src: local("HaasGrotDispTrial-45Light"); }
@font-face { font-family: Haas; font-weight: 500; src: local("HaasGrotDispTrial-65Medium"); }
* { box-sizing: border-box; margin: 0; border-radius: 0; }
body { width: 1600px; background: var(--kratos-void); overflow: hidden; position: relative;
  font-family: Haas, "Helvetica Neue", Arial, sans-serif; color: var(--kratos-bone); }
.abs { position: absolute; }
.stretch { font-family: Stretch, "Stretch Pro", Impact, sans-serif; font-variant-ligatures: none; text-transform: uppercase; line-height: 1; white-space: nowrap; }
.grid { position: absolute; background-image:
  linear-gradient(var(--kratos-grid-major) 1px, transparent 1px), linear-gradient(90deg, var(--kratos-grid-major) 1px, transparent 1px),
  linear-gradient(var(--kratos-grid-minor) 1px, transparent 1px), linear-gradient(90deg, var(--kratos-grid-minor) 1px, transparent 1px);
  background-size: 80px 80px, 80px 80px, 20px 20px, 20px 20px; }
.decor { right: 48px; top: 40px; width: 420px; border-top: 1px solid #ffffff55; padding-top: 10px; display: flex; justify-content: space-between;
  font-weight: 500; font-size: 17px; letter-spacing: 4px; color: #ffffff99; }
.decor:before, .decor:after { content: ""; position: absolute; top: -7px; width: 1px; height: 13px; background: #ffffff99; }
.decor:before { left: 0; } .decor:after { right: 0; }
.tag { background: var(--kratos-gradient-tag); -webkit-background-clip: text; color: transparent; font-weight: 500; }
"""

BANNER = """
<style>
body { height: 1000px; }
.spot { left: 700px; top: 60px; width: 1100px; height: 900px; background: radial-gradient(closest-side, #ffffff2e, #ffffff0f 50%, transparent); }
.neb1 { left: 420px; top: 180px; width: 1000px; height: 800px; background: radial-gradient(closest-side, #7928ca29, #3b82f614 55%, transparent); }
.neb2 { left: -300px; top: 400px; width: 900px; height: 800px; background: radial-gradient(closest-side, #3b82f61c, #7928ca0d 55%, transparent); }
.grid { left: 800px; top: 0; width: 800px; height: 1000px; -webkit-mask-image: radial-gradient(closest-side, #000, transparent); }
.echo { left: 40px; top: 34px; font-size: 45px; letter-spacing: 1px; }
.echo div { margin-bottom: 7px; }
.metal { left: 24px; font-size: 392px; letter-spacing: 2px; filter: url(#metal);
  -webkit-background-clip: text; color: transparent;
  background-image: linear-gradient(112deg, #565656 0%, #8f8f8f 13%, #eeeeee 24%, #ffffff 28%, #8a8a8a 40%, #5a5a5a 52%, #d6d6d6 67%, #ffffff 72%, #929292 84%, #555555 100%); }
.label { font-weight: 500; letter-spacing: 5px; font-size: 20px; color: #ccc; }
</style>
<svg width="0" height="0" style="position:absolute"><filter id="metal" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB">
  <feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" seed="7" result="n"/>
  <feColorMatrix in="n" type="matrix" values="1.5 0 0 0 -0.25  1.5 0 0 0 -0.25  1.5 0 0 0 -0.25  0 0 0 0 1" result="grey"/>
  <feBlend in="grey" in2="SourceGraphic" mode="soft-light" result="grained"/>
  <feTurbulence type="fractalNoise" baseFrequency="0.55" numOctaves="1" seed="21" result="c"/>
  <feColorMatrix in="c" type="matrix" values="3 0 0 0 -1  0 3 0 0 -1  0 0 3 0 -1  0 0 0 9 -5.9" result="specks"/>
  <feComponentTransfer in="specks" result="faint"><feFuncA type="linear" slope="0.38"/></feComponentTransfer>
  <feMerge result="all"><feMergeNode in="grained"/><feMergeNode in="faint"/></feMerge>
  <feComposite in="all" in2="SourceAlpha" operator="in" result="face"/>
  <feFlood flood-color="#ff007f" flood-opacity=".32"/><feComposite in2="SourceAlpha" operator="in"/><feOffset dx="1.5" result="r"/>
  <feFlood flood-color="#3b82f6" flood-opacity=".36"/><feComposite in2="SourceAlpha" operator="in"/><feOffset dx="-1.5" result="b"/>
  <feMerge><feMergeNode in="r"/><feMergeNode in="b"/><feMergeNode in="face"/></feMerge>
</filter></svg>
<div class="abs neb1"></div><div class="abs neb2"></div><div class="abs spot"></div><div class="grid"></div>
<div class="abs echo stretch"><div>MEET THE UPGRADE</div><div style="opacity:.62">MEET THE UPGRADE</div><div style="opacity:.34">MEET THE UPGRADE</div><div style="opacity:.14">MEET THE UPGRADE</div></div>
<div class="abs decor"><span>SEC 00</span><span>MARK VII</span></div>
<div class="abs metal stretch" style="top:268px">KRA</div>
<div class="abs metal stretch" style="top:618px;left:44px">TOS</div>
<img class="abs" src="{helmet}" style="right:64px;bottom:52px;height:150px">
<div class="abs" style="right:166px;bottom:60px;text-align:right"><div class="tag" style="font-size:19px;letter-spacing:4px;margin-bottom:9px">BITS GOA</div><div class="label">DESIGN</div></div>
"""

HEADER = """
<style>body { height: 360px; }
.grid { right: 0; top: 0; width: 900px; height: 360px; -webkit-mask-image: linear-gradient(90deg, transparent, #000); opacity: .7; }
.neb { right: -200px; top: -200px; width: 1200px; height: 760px; background: radial-gradient(closest-side, #7928ca29, #3b82f614 55%, transparent); }
</style>
<div class="abs neb"></div><div class="grid"></div>
<div class="abs decor"><span>SEC {number}</span><span>KRATOS</span></div>
<div class="abs" style="left:38px;top:92px;font-weight:300;font-size:32px;letter-spacing:3px;color:var(--kratos-label)">{eyebrow}</div>
<div class="abs stretch" style="left:62px;top:156px;font-size:160px;letter-spacing:3px">{title}</div>
"""

STATS = """
<style>body { height: 250px; }
.row { position: absolute; inset: 22px 0 22px 0; display: flex; border-top: 2px solid var(--kratos-line); border-bottom: 2px solid var(--kratos-line); }
.stat { flex: 1; padding: 42px 38px; } .stat + .stat { border-left: 2px solid var(--kratos-line); }
.num { font-size: 84px; background: var(--kratos-gradient-steel); -webkit-background-clip: text; color: transparent; display: inline-block; }
.cap { margin-top: 18px; font-weight: 500; font-size: 20px; letter-spacing: 4px; color: var(--kratos-muted); }
</style><div class="row">{cells}</div>
"""

PLATE = """
<style>body { height: {height}px; }
.head { left: 38px; right: 48px; top: 34px; display: flex; align-items: baseline; gap: 34px; }
.rows { position: absolute; left: 0; right: 0; top: 116px; bottom: 0; display: flex; flex-direction: column; }
.row { flex: 1; display: flex; border-top: 2px solid var(--kratos-line); }
.cell { flex: 1; position: relative; } .cell + .cell { border-left: 2px solid var(--kratos-line); }
.key { flex: 1.9; }
.fill { position: absolute; inset: 0 0 106px 0; border-bottom: 2px solid var(--kratos-line); }
.bar { position: absolute; left: 38px; top: 34px; bottom: 34px; width: 22px; }
.name { font-size: 27px; margin-bottom: 11px; } .hex { font-weight: 500; font-size: 24px; letter-spacing: 3px; color: var(--kratos-label); }
.text { position: absolute; left: 38px; bottom: 20px; } .beside { left: 86px; bottom: 34px; }
</style>
<div class="abs head"><div class="stretch" style="font-size:52px">{title}</div><div style="font-weight:300;font-size:25px;letter-spacing:1px;color:var(--kratos-label)">{about}</div></div>
<div class="rows">{rows}</div>
"""

METAL = """
<style>body { height: 560px; }
.grid { left: 0; top: 0; width: 1600px; height: 560px; opacity: .55; -webkit-mask-image: linear-gradient(90deg, #000, transparent 80%); }
.t { -webkit-background-clip: text; color: transparent; display: inline-block; white-space: nowrap; }
.cap { font-weight: 500; font-size: 18px; letter-spacing: 4px; color: var(--kratos-muted); }
</style><div class="grid"></div>
<div class="abs" style="left:38px;top:44px"><div class="t tag" style="font-size:52px;letter-spacing:8px">BITS GOA</div></div>
<div class="abs cap" style="right:48px;top:66px">MOLTEN TAG</div>
<div class="abs" style="left:30px;top:138px"><div class="t" style="font-weight:300;font-size:210px;line-height:1;letter-spacing:8px;background-image:var(--kratos-gradient-steel-hero)">MARK VII</div></div>
<div class="abs cap" style="right:48px;top:250px">STEEL, HERO</div>
<div class="abs" style="left:38px;top:384px"><div class="t stretch" style="font-size:128px;background-image:var(--kratos-gradient-steel)">2027</div></div>
<div class="abs cap" style="right:48px;top:446px">STEEL</div>
"""

FOOTER = """
<style>body { height: 400px; } .echo { left: -14px; top: 22px; font-size: 150px; letter-spacing: 2px; } .echo div { margin-bottom: -4px; }</style>
<div class="abs echo stretch"><div>KRATOS</div><div style="opacity:.3">KRATOS</div><div style="opacity:.1">KRATOS</div></div>
<img class="abs" src="{helmet}" style="right:64px;bottom:44px;height:170px">
"""


def stats():
    colors = sum(len(group["colors"]) for group in PALETTE["groups"].values())
    cells = ((colors, "COLOURS"), (len(PALETTE["gradients"]), "GRADIENTS"), (1, "YELLOW PER PIECE"), (0, "CORNER RADIUS"))
    return STATS.replace("{cells}", "".join(
        f'<div class="stat"><div class="num stretch">{n}</div><div class="cap">{caption}</div></div>' for n, caption in cells))


def plate(key, group):
    """Void and Steel are shown as surfaces. Signal and Spectral are never fills, so they get thin bars."""
    colors = list(group["colors"].items())
    surface = key in ("void", "steel")
    per_row = (len(colors) + 1) // 2 if surface else len(colors)
    lead = {"void": "void", "steel": "bone"}.get(key)
    rows = ""
    for i in range(0, len(colors), per_row):
        rows += '<div class="row">'
        for name, c in colors[i:i + per_row]:
            label = f'<div class="name stretch">{c["name"].replace(" ", "<br>")}</div><div class="hex">{c["hex"]}</div>'
            shape, side = ("fill", "") if surface else ("bar", " beside")
            rows += (f'<div class="cell{" key" if name == lead else ""}"><div class="{shape}" style="background:{c["hex"]}"></div>'
                     f'<div class="text{side}">{label}</div></div>')
        rows += "</div>"
    height = 116 + (290 * 2 if surface else 210)
    page = PLATE.replace("{height}", str(height)).replace("{title}", group["name"]).replace("{about}", group["about"]).replace("{rows}", rows)
    return page, height


def find_browser():
    for name in ("msedge", "chrome", "google-chrome", "chromium"):
        if shutil.which(name):
            return shutil.which(name)
    for base in ("PROGRAMFILES", "PROGRAMFILES(X86)"):
        for tail in ("Microsoft/Edge/Application/msedge.exe", "Google/Chrome/Application/chrome.exe"):
            path = Path(os.environ.get(base, "")) / tail
            if path.exists():
                return str(path)
    raise SystemExit("Microsoft Edge or Google Chrome is needed to render the art")


def render(browser, body, height, target):
    css = (ROOT / "palette.css").read_text(encoding="utf-8")
    page = f'<!doctype html><meta charset="utf-8"><style>{css}{BASE}</style>{body}'
    target.parent.mkdir(parents=True, exist_ok=True)
    target.unlink(missing_ok=True)
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        source = Path(tmp) / "page.html"
        source.write_text(page, encoding="utf-8")
        subprocess.run(
            [browser, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
             f"--user-data-dir={tmp}/profile", f"--window-size=1600,{height}", "--virtual-time-budget=3000",
             f"--screenshot={target}", source.as_uri()],
            check=True, capture_output=True, timeout=90,
        )
    if not target.exists():
        raise SystemExit(f"The browser did not write {target}")
    print(target.relative_to(ROOT))


def main():
    browser = find_browser()
    helmet = (ASSETS / "logo" / "helmet.png").as_uri()
    jobs = [
        (BANNER.replace("{helmet}", helmet), 1000, "banner.png"),
        (FOOTER.replace("{helmet}", helmet), 400, "footer.png"),
        (stats(), 250, "stats.png"),
        (METAL, 560, "plates/gradients.png"),
    ]
    jobs += [(*plate(key, group), f"plates/{key}.png") for key, group in PALETTE["groups"].items()]
    for number, (name, (eyebrow, title)) in enumerate(HEADERS.items(), 1):
        body = HEADER.replace("{number}", f"{number:02}").replace("{eyebrow}", eyebrow).replace("{title}", title)
        jobs.append((body, 360, f"headers/{name}.png"))
    with ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(lambda job: render(browser, job[0], job[1], ASSETS / job[2]), jobs))


if __name__ == "__main__":
    main()
