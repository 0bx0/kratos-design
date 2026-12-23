<h1><img src="assets/banner.png" width="100%" alt="Project Kratos design"/></h1>

<p align="right">
	<a href="#philosophy">PHILOSOPHY</a> ——·<br/>
	<a href="#palette">PALETTE</a> ——·<br/>
	<a href="#gradients">GRADIENTS</a> ——·<br/>
	<a href="#usage">USAGE</a> ——·<br/>
	<a href="docs/style-guide.md">STYLE GUIDE</a> ——·<br/>
	<a href="https://kratos-the-rover.github.io/">WEBSITE</a> ——·
</p>

**THE VISUAL LANGUAGE OF BITS GOA'S MARS ROVER TEAM.**<br/>
Heavy, raw, machined, a little dangerous. It should feel like the rover looks.

<img src="assets/stats.png" width="100%" alt="22 colours, 3 gradients, 1 yellow per piece, 0 corner radius"/>

<a id="philosophy"></a>
<img src="assets/headers/philosophy.png" width="100%" alt="How should it feel? Philosophy"/>

**01 // DARK IS THE DEFAULT**<br/>
Every surface starts at `#080808`. Light comes out of the dark. It never fills the canvas.

**02 // TYPE IS THE HERO**<br/>
Headlines are enormous. They bleed off the edge and outsize the photograph.

**03 // METAL, NOT PAINT**<br/>
Big words are chrome or brushed steel, with grain and a hard highlight.

**04 // ONE YELLOW**<br/>
A warning light on a machine. It marks the single most important thing.

**05 // HARD EDGES ONLY**<br/>
Corner radius is 0. Everywhere.

**06 // REAL HARDWARE**<br/>
The actual rover, in dirt, with wires showing.

<a id="palette"></a>
<img src="assets/headers/palette.png" width="100%" alt="What is it made of? Palette"/>

<img src="assets/plates/void.png" width="100%" alt="Void colours, listed below"/>
<img src="assets/plates/steel.png" width="100%" alt="Steel colours, listed below"/>
<img src="assets/plates/signal.png" width="100%" alt="Signal colours, listed below"/>
<img src="assets/plates/spectral.png" width="100%" alt="Spectral colours, listed below"/>

<!-- AUTOGEN:PALETTE START -->
```text
VOID ———————————————————————————————————————————————————————————————————————·
PITCH          #000000   rgb(0, 0, 0)        hsl(0, 0%, 0%)
VOID           #080808   rgb(8, 8, 8)        hsl(0, 0%, 3%)
FRAME          #111111   rgb(17, 17, 17)     hsl(0, 0%, 7%)
PLATE          #141414   rgb(20, 20, 20)     hsl(0, 0%, 8%)
CARBON         #1C1C1C   rgb(28, 28, 28)     hsl(0, 0%, 11%)
SLAG           #202020   rgb(32, 32, 32)     hsl(0, 0%, 13%)

STEEL ——————————————————————————————————————————————————————————————————————·
BONE           #FFFFFF   rgb(255, 255, 255)  hsl(0, 0%, 100%)
CHROME         #D0D0D0   rgb(208, 208, 208)  hsl(0, 0%, 82%)
BODY           #C2C2C2   rgb(194, 194, 194)  hsl(0, 0%, 76%)
LABEL          #B0B0B0   rgb(176, 176, 176)  hsl(0, 0%, 69%)
IRON           #888888   rgb(136, 136, 136)  hsl(0, 0%, 53%)
MUTED          #868686   rgb(134, 134, 134)  hsl(0, 0%, 53%)
SHADE          #555555   rgb(85, 85, 85)     hsl(0, 0%, 33%)
GUNMETAL       #2D2D2D   rgb(45, 45, 45)     hsl(0, 0%, 18%)

SIGNAL —————————————————————————————————————————————————————————————————————·
MOLTEN         #FACC15   rgb(250, 204, 21)   hsl(48, 96%, 53%)
EMBER          #F97316   rgb(249, 115, 22)   hsl(25, 95%, 53%)
CREST          #FFFD3B   rgb(255, 253, 59)   hsl(59, 100%, 62%)
KRATOS YELLOW  #F8E390   rgb(248, 227, 144)  hsl(48, 88%, 77%)
HAZARD         #FFB700   rgb(255, 183, 0)    hsl(43, 100%, 50%)

SPECTRAL ———————————————————————————————————————————————————————————————————·
ORBIT          #3B82F6   rgb(59, 130, 246)   hsl(217, 91%, 60%)
NEBULA         #7928CA   rgb(121, 40, 202)   hsl(270, 67%, 47%)
FRINGE         #FF007F   rgb(255, 0, 127)    hsl(330, 100%, 50%)
```
<!-- AUTOGEN:PALETTE END -->

<a id="gradients"></a>
<img src="assets/headers/gradients.png" width="100%" alt="Where does the metal come from? Gradients"/>

<img src="assets/plates/gradients.png" width="100%" alt="The three gradients set on type: molten tag, steel hero and steel"/>

<!-- AUTOGEN:GRADIENTS START -->
```text
STEEL          #FFFFFF 0%  →  #D0D0D0 50%  →  #888888 100%
STEEL, HERO    #FFFFFF 0%  →  #D0D0D0 35%  →  #888888 70%  →  #555555 100%
MOLTEN TAG     #FACC15 0%  →  #F97316 100%
```
<!-- AUTOGEN:GRADIENTS END -->

All three run left to right.

<a id="usage"></a>
<img src="assets/headers/usage.png" width="100%" alt="How do I use it? Usage"/>

**WEB //** Copy [`palette.css`](palette.css) into your project.

```css
@import "palette.css";

body {
  background: var(--kratos-void);
  color: var(--kratos-body);
}

.stat-value {
  background: var(--kratos-gradient-steel);
  -webkit-background-clip: text;
  background-clip: text;
  color: transparent;
}
```

**ANYTHING ELSE //** Read [`palette.json`](palette.json).

**AI TOOLS //** Paste the [prompt block](docs/style-guide.md#11-prompt-block-for-other-ai-tools).

**CHANGE A COLOUR //** Edit `palette.json`, then rebuild. The second command redraws the images, and needs Edge or Chrome plus the fonts installed.

```sh
python scripts/build.py
python scripts/render_art.py
```

<a id="style-guide"></a>
<a href="docs/style-guide.md"><img src="assets/headers/docs.png" width="100%" alt="Want the full rules? Style guide"/></a>

**03 //** [COLOUR](docs/style-guide.md#3-colour)<br/>
**04 //** [TYPOGRAPHY](docs/style-guide.md#4-typography)<br/>
**05 //** [THE METALLIC TREATMENT](docs/style-guide.md#5-the-metallic-treatment)<br/>
**06 //** [LAYOUT AND COMPOSITION](docs/style-guide.md#6-layout-and-composition)<br/>
**08 //** [COMPONENTS](docs/style-guide.md#8-components)<br/>
**10 //** [DO / DON'T](docs/style-guide.md#10-do--dont-checklist)

Fonts are not included. Stretch Pro, Akira Expanded, Highrise and Neue Haas Grotesk Display each have their own licence. The style guide lists free fallbacks.

<a href="https://kratos-the-rover.github.io/"><img src="assets/footer.png" width="100%" alt="Kratos"/></a>
