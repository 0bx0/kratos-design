"""Render the banner, section headers and footer to PNG.

    python scripts/render_art.py

Needs Microsoft Edge or Google Chrome, and Stretch Pro plus Neue Haas Grotesk
Display installed on this machine. The fonts are not part of this repo.
"""
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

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
.nav { right: 56px; top: 44px; text-align: right; font-size: 15px; letter-spacing: 3px; color: var(--kratos-label); }
.nav div { display: flex; align-items: center; justify-content: flex-end; gap: 14px; margin-bottom: 15px; }
.nav i { width: 36px; height: 1px; background: var(--kratos-label); }
.nav b { width: 2px; height: 2px; background: var(--kratos-label); }
.nav .on { color: #fff; } .nav .on i { width: 56px; background: #fff; }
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
<div class="abs nav"><div class="on">PHILOSOPHY<i></i><b></b></div><div>PALETTE<i></i><b></b></div><div>GRADIENTS<i></i><b></b></div><div>USAGE<i></i><b></b></div><div>STYLE GUIDE<i></i><b></b></div></div>
<div class="abs metal stretch" style="top:268px">KRA</div>
<div class="abs metal stretch" style="top:618px;left:44px">TOS</div>
<img class="abs" src="{helmet}" style="right:64px;bottom:52px;height:150px">
<div class="abs" style="right:166px;bottom:60px;text-align:right"><div class="tag" style="font-size:19px;letter-spacing:4px;margin-bottom:9px">BITS GOA</div><div class="label">DESIGN</div></div>
"""

HEADER = """
<style>body { height: 260px; }
.grid { right: 0; top: 0; width: 760px; height: 260px; -webkit-mask-image: linear-gradient(90deg, transparent, #000); opacity: .7; }
.neb { right: -200px; top: -260px; width: 1100px; height: 700px; background: radial-gradient(closest-side, #7928ca29, #3b82f614 55%, transparent); }
</style>
<div class="abs neb"></div><div class="grid"></div>
<div class="abs" style="left:38px;top:46px;font-weight:300;font-size:30px;letter-spacing:3px;color:var(--kratos-label)">{eyebrow}</div>
<div class="abs stretch" style="left:64px;top:102px;font-size:116px;letter-spacing:3px">{title}</div>
<div class="abs" style="left:0;right:0;bottom:0;height:2px;background:var(--kratos-line)"></div>
"""

FOOTER = """
<style>body { height: 200px; }</style>
<div class="abs" style="left:0;right:0;bottom:36px;height:2px;background:var(--kratos-gunmetal)"></div>
<img class="abs" src="{helmet}" style="left:50%;transform:translateX(-50%);bottom:38px;height:132px">
"""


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
    render(browser, BANNER.replace("{helmet}", helmet), 1000, ASSETS / "banner.png")
    render(browser, FOOTER.replace("{helmet}", helmet), 200, ASSETS / "footer.png")
    for name, (eyebrow, title) in HEADERS.items():
        body = HEADER.replace("{eyebrow}", eyebrow).replace("{title}", title)
        render(browser, body, 260, ASSETS / "headers" / f"{name}.png")


if __name__ == "__main__":
    main()
