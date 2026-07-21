# NEXUS ZERO — scroll site

Gaming headset landing page. Cinematic scroll-film (top ~1/3) + full brand
homepage below. No Higgsfield key configured, so no clips generated here —
site ships with a placeholder dark-gradient canvas (`main.js` falls back to
`devPlaceholder()` automatically when `frames/frames.json` is missing).

## Run it now (placeholder mode)

```bash
python3 -m http.server 4189 -d .
open http://localhost:4189
```

Scroll works, captions fade in/out on schedule, brand sections below render
fully with image placeholders (dashed-labeled boxes) — everything except the
film itself is real today.

## Chapters (7, ~128vh each, 900vh track)

| # | Name | Scroll % | What it shows |
|---|------|----------|----------------|
| 1 | Hero reveal | 0.00–0.12 | NEXUS ZERO floating in dark arena, cyan rim light |
| 2 | Assembly | 0.12–0.24 | Exploded parts fly together (reverse-explosion trick) |
| 3 | Driver glow | 0.24–0.37 | Ear cup cutaway, 50mm driver pulses cyan |
| 4 | 360 turntable | 0.37–0.49 | Full rotation, RGB ring sweeps magenta/cyan |
| 5 | Mic deploy | 0.49–0.61 | Boom mic extends, small white activation flash |
| 6 | Energy pulse | 0.61–0.735 | Lightning-style latency visual across the headband |
| 7 | Final hero | 0.735–1.0 | Camera push-in, lighting blooms, CTA card |

## Generating clips with Google Flow (Veo)

You don't have a Higgsfield key, so use Google Flow instead. Flow takes a
still (optional, for image-to-video) or pure text prompt. Workflow:

1. Generate a **hero still** first (Flow's image mode, or any image model) —
   this is the anchor every clip should visually match. Front-on or 3/4
   view, centered, generous empty space around the product.
2. For every clip below, feed the hero still as the starting frame when
   Flow supports image-to-video; otherwise use the text-to-video prompt
   as-is and keep the style/lighting language consistent across all 7 so
   the cuts don't jar.
3. Download each clip, name it `ch1-hero.mp4` … `ch7-final.mp4`, drop into
   `assets/clips/`.
4. Run `scripts/build_master.py` (copy it from
   `../scroll-site-generator/scripts/build_master.py`) with the config at
   the bottom of this file.

### Hero still prompt

```
A futuristic gaming headset floating centered against a deep black studio
background, matte dark gunmetal ear cups with exposed aluminum accents,
thin cyan (#00f0ff) light strip glowing around each ear cup rim, subtle
magenta accent on the headband stitching, dramatic cyan rim light from
upper left, soft key light from front, generous empty space around the
product, photorealistic 8k commercial product photography, no text, no
logos, no watermark.
```

### Chapter 1 — Hero reveal (image-to-video from hero still)

```
Slow, subtle rotation of the headset as it floats in dark space, cyan rim
light sweeps gently across the ear cup as it turns, the headset stays
perfectly centered and level, locked static camera, no camera movement,
dark studio background unchanged, studio lighting unchanged, slow motion.
```
Negative: `camera movement, camera zoom, camera pan, headset morphing, duplicate headsets, extra objects appearing, hands, people, text, watermark, logo, blur, flicker, background change`

### Chapter 2 — Assembly (reverse-explosion trick)

Generate this, then reverse the downloaded file (`ffmpeg -i in.mp4 -vf reverse -an out.mp4`) so it plays as parts assembling instead of exploding — ends pixel-perfect on the hero.

```
Product explosion animation: the gaming headset completely disassembles,
every component detaches and flies slowly apart — ear cups separate from
the headband, driver units float out of the ear cups, the RGB ring
detaches, ear cushions drift free, ear cup shells split into inner and
outer shells — by the final frame the headset is fully taken apart into
a dozen individual floating parts with large gaps of empty space between
them, exploded view product animation, dark studio background unchanged,
studio lighting unchanged, locked static camera, no camera movement, slow
motion.
```
Negative: same baseline as above.

### Chapter 3 — Driver glow (from last frame of ch2, reassembled state)

```
Extreme close-up on the ear cup driver grille, the 50mm driver membrane
pulses with a soft cyan glow in rhythm like a heartbeat, faint cyan light
bleeds out through the mesh grille, the headset stays perfectly still and
unchanged, dark studio background unchanged, studio lighting unchanged,
locked static camera, no camera movement, slow motion.
```
Negative: same baseline + `driver morphing, grille warping`

### Chapter 4 — 360 turntable (from hero still)

```
The gaming headset rotates slowly and smoothly a full 360 degrees around
its vertical axis while floating in dark space, a thin RGB light ring
around each ear cup sweeps through cyan and magenta as it turns, rim
light sweeps across the surface, constant smooth turntable rotation,
stays centered and level, dark studio background unchanged.
```
Negative: same baseline. (A faint glowing floor ring may appear — keep it, it reads as "gaming" nicely.)

### Chapter 5 — Mic deploy (from ch4 last frame)

```
A slim microphone boom slowly extends and rotates down from the left ear
cup into active position, a small white LED at the mic tip flicks on with
a brief soft flash once fully deployed, the headset stays perfectly still
and unchanged otherwise, dark studio background unchanged, studio
lighting unchanged, locked static camera, no camera movement, slow
motion.
```
Negative: same baseline + `boom detaching, boom disappearing`

### Chapter 6 — Energy pulse / latency visual (from ch5 last frame)

```
Thin lines of cyan electric energy travel rapidly along the headband from
one ear cup to the other and back, a brief elegant pulse of white light
flashes at each ear cup when the energy arrives, the headset stays
perfectly still and unchanged, dark studio background unchanged, studio
lighting unchanged, locked static camera, no camera movement.
```
Negative: same baseline + `headband warping, sparks, fire`

### Chapter 7 — Final hero (from ch6 last frame — the one clip with camera motion)

```
Studio lighting slowly blooms warmer and brighter, cyan and magenta rim
light intensifies, fine surface details glint, very slow smooth subtle
camera push-in toward the headset, dark studio background unchanged.
```
Negative: same baseline (camera-movement exclusion removed for this one clip only).

## Build the frames once clips exist

```json
{
  "clips_dir": "/abs/path/nexus-gaming/assets/clips",
  "frames_dir": "/abs/path/nexus-gaming/frames",
  "master": "/abs/path/nexus-gaming/assets/master.mp4",
  "fps": 12, "width": 1400, "xfade": 0.4,
  "chapters": [
    {"name": "hero",     "file": "ch1-hero.mp4"},
    {"name": "assembly", "file": "ch2-explode.mp4", "reverse": true},
    {"name": "driver",   "file": "ch3-driver.mp4"},
    {"name": "rotation", "file": "ch4-rotation.mp4"},
    {"name": "mic",      "file": "ch5-mic.mp4"},
    {"name": "pulse",    "file": "ch6-pulse.mp4"},
    {"name": "final",    "file": "ch7-final.mp4"}
  ]
}
```

Run `python3 build_master.py '<config above as one line>'` — it prints
per-chapter scroll fractions. Recalibrate every `data-in/hold/out` in
`index.html` to match (currently pre-filled with estimates from the table
above).

## Brand-page images

`assets/img/hero-crop.webp`, `driver-crop.webp`, `rgb-crop.webp`,
`gallery-1..4.webp` are referenced with `onerror` fallback (they just hide
if missing — no broken-image icons). Crop these from the hero still and
rejected candidates once you have them; zero extra generations needed.

## Ports

Next free port per skill convention: 4189 (4173-4188 already used by other
projects per `~/test saas/.claude/launch.json` — not applicable here since
this project lives outside that folder, but 4189 avoids collision if you
later merge it in).
