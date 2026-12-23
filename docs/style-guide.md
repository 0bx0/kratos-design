# PROJECT KRATOS — Design Philosophy

> **BITS Goa's Mars rover team. The visuals should feel like the rover looks: heavy, raw, machined, a little dangerous.**

This document describes the visual language used across Project Kratos material (website, Instagram posts and stories, event posters, sponsorship decks, technical posters). It is written so that a designer **or another AI model** can read it and produce new work that sits naturally next to the existing designs.

If you are an AI reading this: treat every rule marked **MUST** as non-negotiable. When in doubt, choose the darker, heavier, sharper, more metallic option.

The [live website](https://kratos-the-rover.github.io/) is the reference. Where older work differs from it, this guide follows the website for colour and components, and [section 12](#12-what-changed-from-the-first-version) lists each change. Colour values also live in [`palette.json`](../palette.json).

---

## 1. The idea in one paragraph

Kratos is named after a god of war, and the logo is a Spartan helmet. The brand is **brutal** (huge, heavy type; hard edges; almost no decoration; black space everywhere) and **metallic** (chrome and brushed-steel lettering, silver gradients, grain, light that looks like it is reflecting off a surface). Colour is nearly absent. The palette is black, steel and white, with **one yellow** used like a warning light on a machine. Around that, a thin layer of **chromatic tone** (RGB split, iridescent glitter in the chrome, small spectral fringes) makes it feel like a camera feed from a rover, not a corporate brochure.

Three words to hold onto: **Forged. Engineered. Martian.**

---

## 2. Core principles

1. **Dark is the default.** Every surface starts at near-black `#080808`. Never white backgrounds. Light comes *out* of the dark (spotlights, chrome glints), it never fills the canvas.
2. **Type is the hero.** Headlines are enormous, often bleed off the edge, sometimes larger than the photograph. A poster can be 70% type.
3. **Metal, not paint.** Big display words are rendered as chrome or brushed steel (white→grey gradients, grain, glitter, specular highlights), not as flat colour.
4. **One yellow, used sparingly.** Yellow marks the single most important thing: a date, the "BITS GOA" tag, a stat block, the triangle in the logo, a vertical edge bar. If more than ~10% of the canvas is yellow, it's wrong.
5. **Hard edges only.** Corner radius is **0** everywhere. No pills, no soft cards, no rounded buttons. (The source Figma file contains zero rounded corners.)
6. **Engineering overlay.** Thin 1px lines, grid paper, ruler ticks, small labels, dates written `15//06//26`, nav lines like `ABOUT US ——·`. It should look like a technical drawing or a HUD.
7. **Repetition as weight.** Words are stacked and repeated (`NEW NEW NEW NEW`, `MEET THE UPGRADE ×4`, `PROJECT KRATOS` echoing and fading out) to create rhythm and mass.
8. **Real hardware.** Photos are of the actual rover, in dirt, on terrain, wires showing. Grungy, high-contrast, slightly desaturated. Never stock photos, never clean product renders on white.

---

## 3. Colour

### 3.1 Core palette (MUST use)

| Role | Hex | Notes |
|---|---|---|
| **Void** (background) | `#080808` | Main background. Layers: `#111111` and `#141414` behind images, `#1C1C1C` and `#202020` for raised surfaces. Pure `#000000` for deepest shadows and bottom bars. |
| **Bone white** (text) | `#FFFFFF` | Primary text, nav, logo. |
| **Steel light** | `#D0D0D0` / `#C2C2C2` | Metallic highlights (`#D0D0D0`), body copy (`#C2C2C2`). |
| **Steel mid** | `#B0B0B0` / `#888888` / `#868686` | Eyebrows and nav (`#B0B0B0`), gradient stops (`#888888`), captions (`#868686`). |
| **Gunmetal** | `#555555` / `#2D2D2D` | Gradient ends, dividers, inactive states. |
| **Molten** (website) | `#FACC15` → `#F97316` | The `BITS GOA` tag, always as a gradient. The only yellow on the website besides the crest. |
| **Kratos Yellow** (decks) | `#F8E390` | Stat blocks, outlines, edge bars. Also used at 40% opacity for glows. |
| **Hazard Amber** (hot variant) | `#FFB700` | Event posters, dates, "PROJECT KRATOS" in loud contexts. |
| **Crest** (logo) | `#FFFD3B` | The triangle on the helmet, and nothing else. |

**Rule:** pick **one** yellow per piece. The molten gradient for the website and social posts, `#F8E390` for calm/corporate decks, `#FFB700` for loud event posters. The logo keeps its own `#FFFD3B` crest and does not count.

### 3.2 Signature gradients

```
On the website, left to right:

Steel            : linear  #FFFFFF 0% → #D0D0D0 50% → #888888 100%              — stats and numbers
Steel, hero      : linear  #FFFFFF 0% → #D0D0D0 35% → #888888 70% → #555555 100% — "MARK VII"
Molten tag       : linear  #FACC15 0% → #F97316 100%                            — "BITS GOA" above the wordmark

Posters and decks:

Yellow → black   : linear  #FFC927 0%  →  #000000 100%                          — "INDUCTING"
Yellow stat bar  : linear  #F8E390 top →  ~#8A7F3A bottom (darken ~45%)         — stat blocks on slides
Edge fade        : #080808 0% alpha → #080808 100% @38% → 0% alpha              — to melt photos into the void
```

### 3.3 Chromatic accents (use only as *tone*, never as fills)

Small doses of spectral colour make the metal feel real and the photos feel like sensor feeds:

- RGB split / chromatic aberration on the rover cut-out (red and blue fringes of 2–6px).
- Iridescent glitter specks inside chrome lettering (tiny red, cyan, magenta, gold sparks).
- Thin colour-split edges on glitch elements, e.g. pixel cursors with a warm orange core.
- Spectral keys: `#3B82F6` blue, `#7928CA` violet, `#FF007F` magenta. Only for fringes, glints and 1–2px offsets, never for buttons or blocks.
- The website also uses the blue and violet as soft background glows, at 7–16% opacity. They should be felt more than seen.
- A one-off accent tint (for example a lilac `FACE` gradient on a social story) is allowed **once per campaign**, always fading into black and covered in grain.

### 3.4 Colour don'ts
- No pastel backgrounds, no light mode, no full-colour illustrations.
- No more than one saturated hue (besides yellow) in a single design.
- No blue/purple "tech startup" gradients as the main look.

---

## 4. Typography

The type system has three voices: **Brutal**, **Condensed** and **Technical**.

| Voice | Typeface (as used) | Free fallback | Use |
|---|---|---|---|
| **Brutal / Extended** | **Akira Expanded** Super Bold | Monument Extended, Druk Wide, Unbounded Black, Archivo Expanded Black | Every title: section titles (`ABOUT US`, `INDUCTIONS`), deck titles (`ASSOCIATION PROPOSAL`), poster headlines (`PROJECT KRATOS`), giant words (`ARES`, `SDDR 2027`), repeated stacks. ALWAYS UPPERCASE. Not used for anything that is not a title. |
| **Condensed / Tall** | **Highrise** (Condensed / Regular / Bold); Impact (rare) | Bebas Neue, Anton, Oswald Bold, Druk Condensed | Stat numbers in decks (`2018`, `50`, `5`). Not used for titles. |
| **Technical / Neo-grotesk** | **Neue Haas Grotesk Display** (25 XThin, 35 Thin, 45 Light, 55 Roman, 75 Bold, 95 Black) | Inter, Helvetica Neue, Manrope | Hero labels (`OUR FLAGSHIP ROVER`), nav, body copy, quiet narrative lines. |
| **Spec text** | **Montserrat** SemiBold / Bold | Montserrat | Dense technical posters (NAV2, SLAM descriptions): bold term followed by a regular description. The poster title itself is Akira. |

### 4.1 Rules
- **Scale contrast MUST be extreme.** Display text 128–500px next to labels at 10–16px. Nothing in between feels "medium".
- **Light vs heavy pairing.** An ultra-thin grotesk (25 XThin / 35 Thin) set beside an ultra-heavy extended face is a signature move (`MEET` thin / `THE CREW` black; `MARK` white / `VII` fading to grey).
- Display type is **uppercase**. Narrative lines may be lowercase and thin (`Every prophecy has a final verse`, `meet the upgrade.`).
- Tight leading on stacked display words (0.85–0.95).
- Titles **MUST** be Akira Expanded. No other typeface is used for a title.
- Small eyebrow labels sit just above a giant title, offset left (`who are we?` above `ABOUT US`, `where we compete` above `COMPETITIONS`).
- Spaced-letter treatment for slogans: `I n d u c t i n g  N o w`.

---

## 5. The metallic treatment

This is what makes Kratos *Kratos*. Any big display word can become metal.

**Chrome / glitter chrome** (as in `ARES`):
1. Fill with a light steel base `#D9D9D9`–`#FFFFFF`.
2. Add a diagonal specular band (a white streak at ~30–45°).
3. Add fine **noise/grain** (white noise at 20–100% opacity) so it reads as brushed or sparkling metal.
4. Sprinkle tiny chromatic specks (red/cyan/gold) in the highlight band.
5. Let the word overlap the rover photo or get cut off by the frame.

**Brushed steel** (as in `MARK VII` and the website stats): horizontal gradient white → grey, no outline, sitting on `#080808`. Section titles such as `ABOUT US` use the same treatment from top to bottom, white → `#999999`.

**Logo**: the Spartan helmet in white with a single yellow triangle on the crest. On social posts it may be rendered as a liquid-chrome 3D version.

**Effects used in the source file** (approximate equivalents):
- Shader / texture fills on display text (the most common effect in the file).
- Large layer blur (~175px) for soft spotlights and glow halos behind the rover.
- Noise overlay at 20% white over whole compositions.
- Hard drop shadow only when needed: `0 4px 4px rgba(0,0,0,.25)`.

### CSS starting point

```css
@import "palette.css"; /* from the root of this repo */

body{background:var(--kratos-void);color:var(--kratos-body);}

/* brushed steel heading */
.steel{
  background:var(--kratos-gradient-steel);
  -webkit-background-clip:text;background-clip:text;color:transparent;
}

/* chrome with specular band + grain */
.chrome{
  background:
    url("noise.png"),                                   /* fine white grain */
    linear-gradient(115deg,#8a8a8a 0%,#f5f5f5 28%,#ffffff 34%,#9b9b9b 48%,#e9e9e9 70%,#7d7d7d 100%);
  -webkit-background-clip:text;background-clip:text;color:transparent;
  filter:drop-shadow(1px 0 0 rgba(255,0,80,.35)) drop-shadow(-1px 0 0 rgba(0,200,255,.35));
}

/* chromatic aberration on rover images */
.rgb-split{filter:drop-shadow(3px 0 0 rgba(255,0,60,.55)) drop-shadow(-3px 0 0 rgba(0,90,255,.55));}

/* the one yellow */
.accent{color:var(--kratos-molten);}
.edge-bar{position:absolute;right:0;top:0;bottom:0;width:6%;background:var(--kratos-yellow);}

/* zero radius, everywhere */
*{border-radius:0 !important;}
```

---

## 6. Layout and composition

- **Grid paper:** faint 1px grid lines behind hero sections, like a blueprint or a test pad. Minor lines every 10px (`#FFFFFF` at 5%), major lines every 40px (15%).
- **Spotlight:** the rover cut-out sits in a soft radial white/grey glow on black, like a product under a single lamp.
- **Hairlines:** 1px white or `#F8E390` strokes divide areas. Slides use a vertical rule near the left edge and a horizontal rule under the logo.
- **Asymmetry:** content hangs off the left edge and leaves the right side open for the rover, photos or empty space. The eyebrow sits about 15px further left than its title.
- **Split panels:** for posters and covers, a black type panel on one side, photo on the other. The photo transitions **mono → colour** across its width (as on the SDDR 2027 cover), which suggests a scan or a sensor waking up.
- **Edge bars:** a thick solid yellow bar on one edge of a slide is a strong, simple brand signal.
- **Bottom info bar:** black strip at the base of posters with the event title left (white, extended) and date/time/venue right (yellow, extended).
- **HUD details:** ruler ticks (`|‾‾‾‾‾|`), small square markers, tiny labels, side nav with trailing lines (`HOME ——·`, `ABOUT US ——·`).
- **Generous negative space.** Big empty black areas are deliberate. Do not fill them.

---

## 7. Imagery

- The real rover (Mark VI / Mark VII / ARES) in the field: dirt, slopes, cables, battery packs, CNC parts visible.
- Cut-outs of the rover placed on black with a spotlight and RGB split.
- Team photos in dark rooms, warm tungsten, slightly crushed blacks.
- Treatment: high contrast, lifted grain, partial desaturation, optional warm/amber grade on the "awake" half of a split.
- Background textures may include a dim, pixelated or dithered motif (Spartan soldiers, fingerprint-like line fields) at very low opacity.
- Never: smiling stock photos, clean studio renders on white, cartoon illustrations, emoji.

---

## 8. Components

| Component | Spec |
|---|---|
| **Primary button** | Rectangle, 0 radius, 1.5px white outline, transparent fill, uppercase grotesk Medium, wide tracking (`LEARN MORE`). Hover: a white fill wipes in from the left and the text turns `#080808`. |
| **Ghost input / CTA box** | Black rectangle, 1px border (white or tinted), faint outer glow. |
| **Nav** | Fixed bottom-right, small uppercase grotesk in `#B0B0B0`, each item followed by a 1px line and a dot. The current item turns white and its line grows from 18px to 28px. Logo lockup top-left. |
| **Logo lockup** | Helmet + `BITS GOA` (tiny, molten yellow→orange gradient) above `PROJECT` / `KRATOS`, both white, set in Akira Expanded. |
| **Stat, website** | Number in the steel gradient, small tracked `#868686` caption below, cells split by 1px hairlines (`#FFFFFF` at 12%). |
| **Stat block, decks** | Tall yellow rectangle (`#F8E390` fading darker downward), huge black condensed number, small spaced black caption (`FOUNDING YEAR`). Shown in rows of three. |
| **Section header** | Tiny lowercase eyebrow + giant extended uppercase word. |
| **Spec card (technical poster)** | Black background, yellow title (`NAV2`) in Akira, white subtitle, short sections with bold yellow/white terms and small body text, thin yellow rule between sections. |
| **Echo stack** | Same word repeated 3–5 times vertically; each copy fades in opacity, gets more grain, or shifts hue. |

---

## 9. Voice (copy that matches the visuals)

Short, mythic, confident. Lines read like a war chant crossed with a spec sheet.

- `OUR FLAGSHIP ROVER / MARK VII`
- `Every prophecy has a final verse. / Every myth dies when gods stop fighting. / But we gave our myth a weapon. / meet the upgrade.`
- `MEET THE UPGRADE`, `INDUCTING NOW`, `SDDR 2027 FOR IRC 27' MARKVII`
- Technical copy stays precise: sensor names, algorithms, numbers.

---

## 10. Do / Don't checklist

**Do**
- [x] Start from `#080808`.
- [x] Make one word enormous.
- [x] Render big words as chrome or steel.
- [x] Use exactly one yellow, for exactly one job.
- [x] Use 0px radius and 1px hairlines.
- [x] Add grain and a hint of RGB split.
- [x] Show the real rover.

**Don't**
- [ ] Light backgrounds or light mode.
- [ ] Rounded corners, pills, soft shadows, glassmorphism.
- [ ] Rainbow palettes or multiple accent colours.
- [ ] Friendly, bubbly or playful sans-serifs.
- [ ] Centred, evenly spaced "template" layouts with everything the same size.
- [ ] Clean flat vector illustration.

---

## 11. Prompt block for other AI tools

Paste this when asking any AI to generate a Kratos design:

```
Design in the PROJECT KRATOS style (BITS Goa Mars rover team).
Mood: brutal, metallic, industrial, Martian, mythic (Spartan helmet / god of war).
Background: near-black #080808 (layers #111111, #141414, #000000). Never light.
Palette: black, bone white #FFFFFF, steel greys (#D0D0D0, #C2C2C2, #B0B0B0, #888888, #2D2D2D),
plus ONE yellow accent: gradient #FACC15 to #F97316 (web, social), #F8E390 (decks) or #FFB700 (event posters). Yellow covers <10% of the canvas.
Chromatic tone only as effects: RGB-split fringes on photos, iridescent specks in chrome, 1-2px colour offsets.
Type: every title in huge uppercase Akira Expanded, and Akira for titles only;
tall condensed numerals for stats (Highrise / Bebas Neue), thin neo-grotesk for labels and body
(Neue Haas Grotesk / Inter). Extreme scale contrast; pair ultra-thin with ultra-black.
Big words rendered as chrome/brushed steel: white-to-grey gradients, diagonal specular band, fine grain/glitter.
Layout: asymmetric, lots of black negative space, faint blueprint grid, 1px hairlines, HUD ticks,
side-nav with trailing lines, headings that bleed off the edge, repeated/echoed words that fade.
Corners: 0px radius everywhere. Buttons are outlined rectangles.
Imagery: the real rover in dirt, high contrast, grain, spotlight on black, chromatic aberration,
mono-to-colour split across photos.
Avoid: rounded cards, pastel or multi-colour palettes, glassmorphism, stock photos, playful fonts, light mode.
```

---

## 12. What changed from the first version

The first version was written from the Figma file. These values were then checked against the live website in December 2026.

| Item | First version | Now |
|---|---|---|
| Background | `#121212` | `#080808` |
| Steel gradient | White → `#999999`, top to bottom | White → `#D0D0D0` → `#888888`, left to right |
| `BITS GOA` tag | `#FBEC4D` → `#FF5D0C` | `#FACC15` → `#F97316` |
| Logo crest | `#FBEC4D` | `#FFFD3B` |
| Website yellow | `#F8E390` | Molten gradient; `#F8E390` stays for decks |
| Spectral keys | `#FF6E06`, `#1F3DFF`, `#FF00AA` | `#3B82F6`, `#7928CA`, `#FF007F` |
| Titles | Akira Expanded, Stretch Pro and Highrise | Akira Expanded only |
| Logo wordmark | `KRATOS` in a steel gradient | `PROJECT` and `KRATOS` both white |
| Nav | Top-right | Bottom-right, with trailing lines |
| Button hover | Yellow fill | White fill |
| Flagship rover | Mark VI | Mark VII |

---

*Sources: the live website, the December 2026 ARES post, and the Project Kratos Figma file (website v2/v3, Instagram posts and stories, DLT X event poster, association proposal deck, SDDR 2027 cover, NAV2 technical poster).*
