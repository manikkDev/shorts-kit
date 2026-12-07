# 04 — Motion craft, captions, backgrounds, transitions (enforced through code)

Research date: 2026-12-07. Scope: faceless 55–60 s explainer shorts, 1080×1920, 60 fps, Remotion 4.0.547 (React/SVG,
optional three.js), ElevenLabs voice. First channel: Swertz Decoded. Approved look: flat 2.5D illustrated explainer,
a clear picture for every idea, real camera moves, match cuts, page-turn / x-ray wipes, **no glow, no neon**.
Nothing was installed for this report.

Builds on (does not repeat): `channel-system/decoded/research/05-motion-craft.md` (3D camera, post FX, sub-frame
blur in three.js), `06-critic-v3.md` (caption and HUD failures of GPS v3), `03-retention-captions.md` (safe zones,
pacing), and the house code in `remotion/src/shorts/card/` + `faceid/` + `lib/motion.ts`.

Tags: **[src]** = docs/articles (§9), **[house]** = read in our code or research, **[craft]** = practice-based rule.

---

## 0. What the house code already does, and what it is missing [house]

Good, keep: every scene is a pure function of `t` on real word times (`T.word`); one easing family (gps5 `ein/eout/io`,
base 0.4 s); closed-form springs (`lib/motion.ts`: snappy/smooth/heavy/playful, `hit()` releases early so the move
reads on the word); hard-cut caption pages at a fixed line; flat 3-tone shading with one top light; page turn and x-ray
wipe as hand-written `clipPath` transitions; one grain layer; `BandMask` dims art behind the caption line.

Missing (each is a "generic" tell the owner feels):
1. **No parallax.** `Cafe` takes `dx/dy` per layer but nothing drives them; the camera is one SVG transform for the
   whole world, so a camera move looks like a flat picture being scaled.
2. **Straight-line camera.** `cafeCam` lerps pan points; no arcs, no drift, so moves feel like a slide zoom.
3. **No motion blur** anywhere in the shorts; snap zooms (0.3 s) and slides strobe at 60 fps.
4. **Shake is periodic** (`sin(t*97)`, `cos(t*83)`): every hit shakes the same way. `@remotion/noise` is installed
   but unused.
5. **Static grain** (`feTurbulence seed=11`): a fixed grain over a moving camera reads as dirt on the screen.
6. **`@remotion/paths` installed, unused**: no arc paths, no draw-on, no path morphs.
7. Keyframes are written as nested `lerp(…, io(…))` chains; there is no keyframe track with per-segment easing, so
   multi-key moves get hand-stitched and their velocities do not match at the joins.

Installed today: `@remotion/noise`, `@remotion/paths`, `@remotion/effects`, `@remotion/three`, `three`. **Not**
installed: `@remotion/transitions`, `@remotion/motion-blur`, `@remotion/shapes` (all need an OK). Every recipe below
works with what is installed.

---

## 1. Motion language spec (numbers at 60 fps)

### 1.1 Time grid
- **Base unit 0.4 s = 24 frames.** Quantise every duration to **6 frames (0.1 s)**. Cut and land on the word:
  release `hit()`-style so the move *reads* on the word's first frame (lead = max(3 f, ¼ of settle)).
- Pick durations by **size and distance**, not one number: `d ≈ d0·√(distance / d0_distance)` [src: easing refs in
  animation-principles skill]. 24 f for 200 px ⇒ ~48 f for 800 px.

| Event | Frames (s) | Curve |
|---|---|---|
| Micro state change (tick, chip lights, active word colour) | 6–12 (0.1–0.2) | `snap` or step |
| Small element in (label, icon, pip) / out | 18–24 in / 12–16 out | `out` / `in` |
| Object enters the set (prop, device, card) | 24–36 | `out` or spring `smooth` |
| Hero arrival / big type | 30–48 | `snap` or spring `heavy` |
| Reframe (small camera correction) | 36–72 (0.6–1.2) | `io` |
| Push / pull / arc / crane | 120–240 (2–4) | `io`; `out` if entering after a cut |
| Snap zoom / crash punch | 12–18 | `snap` (enter) |
| Whip (out + in) | 12–20 total, cut at peak speed | `whipIn` then `snap` |
| Mask / iris / x-ray wipe | 24–42 | `io` |
| Page turn | 30–36 | `io` (edge) |
| Zoom-through | 36–60 | `whipIn` into the hole, `snap` out |
| Readable hold after a move lands | ≥ 48–72 (0.8–1.2) | micro-drift only |

### 1.2 Easing vocabulary (five curves + step; a sixth needs a written reason)
| Name | cubic-bezier | Use |
|---|---|---|
| `out` (house OUT) | 0.22, 1, 0.36, 1 | default entrance / landing |
| `snap` (expo out) | 0.16, 1, 0.3, 1 | arrivals after a cut, crash zoom, facts that "click" |
| `in` (house IN) | 0.4, 0, 1, 1 | exits (exits are 30–40 % shorter than entrances) |
| `io` (house IO) | 0.65, 0, 0.35, 1 | anything that moves and stays on screen; camera |
| `whipIn` | 0.7, 0, 0.84, 0 | accelerate into a whip, zoom-through, page edge leaving |
| `step` | — | holds, digital displays, "on twos" texture |
`linear` only for constant drift (conveyor, rotation at constant rpm, flowing dashes). Speed-graph thinking [src: speed
graph]: every discrete move has a speed curve that starts or ends at 0; a curve that is **already moving** at frame 0 of
a shot (`out`/`snap`) is how a cut feels continuous. Two moves on one property join with **matching speed** at the key
(use the track helper in §1.6, not two separate lerps).

### 1.3 Springs (lib/motion.ts presets mapped to Remotion `spring()`)
Remotion `spring()` defaults are `mass 1, damping 10, stiffness 100` [src] ⇒ damping ratio ζ = 10/(2·√100) = **0.5 ⇒
~16 % overshoot**. Never call `spring()` with the default config in this kit. Equivalents of our presets (mass 1):

| Preset | response / ζ | Remotion `{stiffness, damping}` | Overshoot | Use |
|---|---|---|---|---|
| `snappy` | 0.22 s / 0.80 | 816 / 46 | 1.5 % | pips, chips, highlight bars |
| `smooth` | 0.40 s / 0.86 | 247 / 27 | 0.5 % | objects, panels, camera reframe |
| `heavy` | 0.55 s / 1.00 | 130 / 23 | 0 | big type, hero lockups, devices |
| `lively` (new) | 0.35 s / 0.65 | 322 / 23 | ~7 % | one landing per scene that should feel physical |
| `playful` | 0.50 s / 0.45 | 158 / 11 | ~20 % | mascot/sticker only; never in Decoded |
Overshoot = exp(−πζ/√(1−ζ²)). Keep using the closed-form `lib/motion.ts` (works at sub-frame times for blur).

**Overshoot budget** [craft]: text and captions 0 %; UI-like chips ≤ 3 %; objects landing ≤ 7 %; rigid devices
(phone, card, chip) 0 % overshoot in scale — express weight with a 2–4° lean into the travel direction instead.
`easeOutBack (0.34, 1.56, 0.64, 1)` (house `pop`) overshoots ~10 %: small things only, ≤ 3 per short.

### 1.4 Stagger, overlap, follow-through
- **Causal stagger, not DOM order.** Items start when the cause reaches them: `delay = distance_from_source / v`
  with v = 1500–3000 px/s (a ripple from the coil, the tap point, the satellite). Reading-order stagger (left→right)
  is the fallback for lists only: 3–5 f per item, cap the group at 36–48 f, ≤ 6 items [src: animation-principles refs].
- **Overlap inside one object** [src: follow-through]: the body leads; attached parts trail. Contact shadow lags 1–2 f
  and its size/opacity follows height; labels 4–6 f; leader line draws first (8–12 f), label lands 4 f after the line.
- **1/3 rule**: at most ~1/3 of elements in primary motion at once; the rest hold or drift.
- **Squash/stretch for flat art**: volume-preserving `sx = 1 + s, sy = 1/(1+s)`, |s| ≤ 0.08 on soft things (drops,
  dots, blobs) for 4–6 f on impact; rigid objects never squash.
- **Arcs**: anything organic or thrown travels on an arc (bow 10–25 % of the distance); only mechanical things
  (slides, rails, cursors on UI) travel straight.

### 1.5 Hold rules
- Hold → move → hold. The **hero** holds still ≥ 0.8 s after landing; the **world** never freezes: camera drift
  ≤ 6 px/s plus parallax, or an ambient mechanism (flowing dashes, ticking hand). Nothing fully static > 1.5 s [house 05].
- After a hit (shake, flash, impact SFX), **0.3 s** of no new primary motion so the hit registers.
- Text never moves while it is being read: labels may drift with the world, never re-centre.
- Reading time on screen ≥ words/3 + 0.5 s.

### 1.6 Code: the shared motion kit (pure functions of t in seconds)

```ts
// motion-kit.ts — one file, imported by every short. Deterministic, works at sub-frame t.
import { Easing } from "remotion";
import { noise2D } from "@remotion/noise";
import { getLength, getPointAtLength, getTangentAtLength } from "@remotion/paths";
import { step, type SpringName } from "../lib/motion";

export const E = {
  out: Easing.bezier(0.22, 1, 0.36, 1),
  snap: Easing.bezier(0.16, 1, 0.3, 1),
  in: Easing.bezier(0.4, 0, 1, 1),
  io: Easing.bezier(0.65, 0, 0.35, 1),
  whipIn: Easing.bezier(0.7, 0, 0.84, 0),
  step: (_: number) => 0, // value jumps at the next key
  lin: (k: number) => k,  // constant drift only
};
export const clamp01 = (v: number) => Math.max(0, Math.min(1, v));
export const seg = (t: number, a: number, b: number) => clamp01((t - a) / (b - a));
export const lerp = (a: number, b: number, k: number) => a + (b - a) * k;

/** Keyframe track with per-segment easing. `ease` is the curve INTO that key. Keys sorted by t. */
export type Key = { t: number; v: number; ease?: (k: number) => number };
export const kf = (t: number, keys: Key[]) => {
  if (t <= keys[0].t) return keys[0].v;
  for (let i = 1; i < keys.length; i++) {
    const a = keys[i - 1], b = keys[i];
    if (t <= b.t) return lerp(a.v, b.v, (b.ease ?? E.io)((t - a.t) / (b.t - a.t)));
  }
  return keys[keys.length - 1].v;
};
// usage: const zoom = kf(t, [{t: 0, v: 1}, {t: T.not - 0.05, v: 1.08, ease: E.lin}, {t: T.not + 0.25, v: 2.3, ease: E.snap}]);

/** Quadratic arc from a to b, bowed by `bow` × distance (+ = left of travel). k is already eased. Returns x, y, angle. */
export const arc2 = (a: [number, number], b: [number, number], k: number, bow = 0.18) => {
  const dx = b[0] - a[0], dy = b[1] - a[1];
  const c = [(a[0] + b[0]) / 2 - dy * bow, (a[1] + b[1]) / 2 + dx * bow];
  const u = 1 - k;
  const x = u * u * a[0] + 2 * u * k * c[0] + k * k * b[0];
  const y = u * u * a[1] + 2 * u * k * c[1] + k * k * b[1];
  const tx = 2 * u * (c[0] - a[0]) + 2 * k * (b[0] - c[0]), ty = 2 * u * (c[1] - a[1]) + 2 * k * (b[1] - c[1]);
  return { x, y, deg: (Math.atan2(ty, tx) * 180) / Math.PI };
};
/** Designed motion path (SVG d): constant speed along the length, with orientation. */
export const along = (d: string, k: number) => {
  const L = getLength(d) * clamp01(k);
  const p = getPointAtLength(d, L), tg = getTangentAtLength(d, L);
  return { x: p.x, y: p.y, deg: (Math.atan2(tg.y, tg.x) * 180) / Math.PI };
};

/** Overlap: part i of one object follows the leader `lag` s later on its own spring. */
export const follow = (t: number, t0: number, i: number, lag = 3 / 60, p: SpringName = "smooth") =>
  step(t - t0 - i * lag, p);
// body = follow(t, T.wakes, 0); shadow = follow(t, T.wakes, 0.5); label = follow(t, T.wakes, 2, 2 / 60, "snappy")

/** Anticipation + overshoot in one curve: dips to -a over `wind` s (eases into the dip), then springs to 1.
 *  Start it at word - wind so the release lands on the word. */
export const antic = (t: number, t0: number, wind = 0.1, a = 0.08, p: SpringName = "snappy") => {
  const u = t - t0;
  if (u <= 0) return 0;
  if (u < wind) return -a * Math.sin((Math.PI / 2) * (u / wind));
  return -a + (1 + a) * step(u - wind, p);
};
// y = lerp(y0, y1, antic(t, T.tap - 0.1, 0.1, 0.06, "lively"))

/** Smooth deterministic wander (px or deg). hz 0.2–0.6 = handheld drift; 6–12 = shake. */
export const drift = (seed: string, t: number, amp: number, hz = 0.35) =>
  amp * (0.7 * noise2D(seed, t * hz, 0) + 0.3 * noise2D(seed, t * hz * 2.03, 7.1));
/** Impact shake: trauma decays as (1-k)^2 over d s; each hit gets its own seed, so no two shakes match. */
export const shake = (seed: string, t: number, t0: number, amp = 10, d = 0.35): [number, number] => {
  if (t < t0 || t > t0 + d) return [0, 0];
  const tr = (1 - (t - t0) / d) ** 2;
  return [amp * tr * noise2D(seed + "x", t * 11, 0), amp * tr * noise2D(seed + "y", t * 11, 3)];
};
```

### 1.7 Code: 2.5D camera rig with parallax
One camera, many depth planes. Depth `d`: 0 = focus plane (the hero), 0.3–0.8 = background, 1 = sky (never moves),
negative = foreground (moves faster than the camera, may be blurred). Far planes also zoom less.

```tsx
export type Cam = { x: number; y: number; zoom: number; rot?: number }; // world point at screen centre
export const camKeys = (t: number, K: { x: Key[]; y: Key[]; zoom: Key[]; rot?: Key[] }, seed = "cam"): Cam => ({
  x: kf(t, K.x) + drift(seed + "x", t, 4), y: kf(t, K.y) + drift(seed + "y", t, 3),
  zoom: kf(t, K.zoom) * (1 + 0.004 * drift(seed + "z", t, 1, 0.2)), rot: (K.rot ? kf(t, K.rot) : 0) + drift(seed + "r", t, 0.15),
});
/** SVG transform for a plane at depth d. Layers are drawn in world coords designed for cam {540, 960, 1}. */
export const plane = (c: Cam, d: number) => {
  const f = 1 - d, z = 1 + (c.zoom - 1) * f;
  return `translate(540 960) rotate(${(c.rot ?? 0) * f}) scale(${z}) translate(${-(540 + (c.x - 540) * f)} ${-(960 + (c.y - 960) * f)})`;
};
// <g transform={plane(cam, 0.75)}><BackWall/></g> <g transform={plane(cam, 0.4)}><Shelf/></g>
// <g transform={plane(cam, 0)}><Counter/><Card/></g> <g transform={plane(cam, -0.35)}><CupRimForeground/></g>
```
Rules: 4–6 planes; parallax factors spaced so neighbours differ by ≥ 0.15; travel the camera on `arc2` between framings
for any move > 300 px; the foreground plane only exists in shots where the camera moves (it sells the move).

### 1.8 Code: motion blur for SVG/DOM scenes (no install)
Our scenes take `t`, so sub-frame accumulation is free to write. Stacking K layers where layer *i* has opacity
1/(i+1) gives each sample weight 1/K exactly. At 60 fps a 180° shutter is 0.5 frame; whips use up to 1.0 [house 05].

```tsx
export const Blur: React.FC<{ t: number; S: React.FC<{ t: number; sub?: number }>; k?: number; shutter?: number }> =
  ({ t, S, k = 6, shutter = 0.5 }) =>
    k <= 1 ? <S t={t} /> : (
      <>{Array.from({ length: k }, (_, i) => (
        <AbsoluteFill key={i} style={{ opacity: 1 / (i + 1) }}>
          <S t={t + (((i + 0.5) / k - 0.5) * shutter) / 60} sub={i} />
        </AbsoluteFill>
      ))}</>
    );
// k from speed: const k = camSpeedPxPerFrame(t) > 30 ? 6 : 1;
```
Caveats: (a) each sample must be an opaque full frame (scene paints its own background); (b) any `id` whose content
depends on t (`clipPath`, `mask`, gradients) must be suffixed with `sub`, or all samples share sample 0's clip; (c) cost is
×k, so only on fast frames. Cheap alternative for a single whipping group: `<feGaussianBlur stdDeviation={`${min(48, v·0.45)} 0`}/>`
(v = px/frame, axis-aligned only). `@remotion/motion-blur` `<CameraMotionBlur>` does the same averaging (default 10
samples, 180°) but needs an install and is "destructive to colours" per its docs [src]; never around a `ThreeCanvas`.

---

## 2. Anti-slop catalogue (generic tells → fix)

| # | Generic tell | Fix (enforceable) |
|---|---|---|
| 1 | Everything fades in (opacity only) | Entrances move 2–3 properties tied to cause: y/x from the source + opacity + scale or clip. Lone fades banned except captions. |
| 2 | Linear starts/stops | `E.*` curves only; lint rule: no `interpolate()` without `easing`, no raw `lerp(a,b,seg())` on a discrete move. |
| 3 | Uniform timing (every element 0.4 s) | Durations from the §1.1 table by size/distance; at least 3 distinct durations per scene. |
| 4 | Same "pop" (y 24 + scale 0.94) on every element [06 #17] | Pop is for ≤ 3 small items per short; objects enter from where they come from (slot, hand, wire, off-frame edge). |
| 5 | `spring()` default config (16 % bounce) on serious content | Only presets in §1.3; text 0 % overshoot. |
| 6 | Centred everything, symmetric frames | Hero on a third line or at y 0.35–0.55 H; asymmetric balance with one counterweight. Centre only for a deliberate "icon" shot. |
| 7 | Hero small in a big empty frame | Hero ≥ 40 % of frame height in hooks, ≥ 25 % otherwise; dead space ≤ 30 % of the title zone. |
| 8 | Gradient blob / mesh / aurora background | A place: wall, floor, horizon, light pool, set dressing (§4). Gradients only as stepped light pools or atmosphere. |
| 9 | Floating glass card in a dark void | Information lives on objects in the world (screen, label on a part, paper note), or a flat solid panel anchored to an edge. No `backdrop-filter`. |
| 10 | Glow, neon edges, bloom, coloured shadows | Banned. Emphasis by value contrast, size, a 2–3 px light edge, or a flat highlight shape. Shadows are neutral, one direction. |
| 11 | Filler particles / bokeh / constellation dots | Particles only if they are the mechanism (field lines, signal packets, dust in a torch beam). |
| 12 | Emoji or mixed icon sets | Draw icons as SVG in theme colours, one stroke width; or one icon set per short. |
| 13 | Captions bounce/pop word by word | Whole page shown at once, colour-only active word (§3). |
| 14 | Auto-width pill that jitters as words build | No pill; or fixed-width reserved layout; never re-centre while speaking [06 Part 1]. |
| 15 | Five type styles in the first 7 s [06] | One caption system + one title style per short; same band. |
| 16 | Every number counts up / slot-machine digits | Count only when the counting *is* the idea; else the number arrives on its word, tabular figures. |
| 17 | Fake HUD, mono micro-labels, status pills | Delete. Labels ≥ 40 px and only if they add info the voice does not. |
| 18 | Slow zoom as the only camera idea | Camera plan with 10–16 beats; ≥ 3 move types per short (push, arc, crane, whip, rack, pull-out). |
| 19 | Straight camera lerps; new shot starts from rest | `arc2` travel; after a cut the camera is already moving (`out`/`snap`). |
| 20 | One transform for all layers (no parallax) [house] | `plane(cam, d)` with 4–6 depths. |
| 21 | Dissolves between scenes, or random wipes (star, spin, cube) | Motivated transition from §5, max one big one per ~10 s, else hard cut on the word. |
| 22 | Decorative whips / light sweeps | Whip only to change place/subject on a "but/so" line; sweep only as a real light passing. |
| 23 | Periodic shake, shake on many beats | `shake()` with a seed per hit; ≤ 2 hits per short. |
| 24 | Fast moves strobe (no blur) / blur on everything | `Blur` on frames > 30 px/frame; static frames sharp. |
| 25 | Stagger in DOM order | Causal stagger from the source (§1.4). |
| 26 | Everything moves at once | 1/3 rule; one hero move per beat. |
| 27 | Sine "breathing" scale on idle elements | Idle = noise drift of the camera, or the mechanism running (ticks, flow); objects themselves stay still. |
| 28 | Label repeats the caption [06 #12] | One text per idea; a label must add a number/name the voice does not say. |
| 29 | Pure #000 / flat solid backgrounds, pure #FFF text on light | Base L 8–15 % with a hue; text off-white (#F4F1EA-ish) or ink. |
| 30 | Rainbow accents; accent without meaning | Colour = meaning table per short (≤ 3 accents, each one job). |
| 31 | Same drop shadow on everything | Contact shadow (tight, dark) + cast shadow (soft, offset away from the one light); size by height above the surface. |
| 32 | One flat fill per object (stickers) | 3 tones per object (base/shadow/light) + an edge line or rim from the key light. |
| 33 | Primitives as illustration at close range | Close-ups need 3 detail scales: silhouette, parts, surface marks (screws, seams, wear, print). |
| 34 | 2D cards over a dimmed world for long stretches [06 #5] | Cards ≤ 3 s; the world stays bright; diagrams happen *in* the world. |
| 35 | Fade from black / end card / Follow button | Frame 0 is moving; last frame matches frame 0 (loop). |
| 36 | Static grain (dirty screen) or no grain (banding) | Grain re-seeded on twos-of-twos: `seed = floor(t * 12)`, opacity 0.08–0.12, overlay. |
| 37 | Text arrives before or long after its word | Onset = word start − 2…3 f; never before the voice (spoiler rule). |

---

## 3. Captions: four premium systems

Common to all (house rules, kept): fixed band, line centre **y = 1150** (bottom edge ≤ 1250), max width 700 px,
one line, 2–4 words (≤ 20 chars), pages split by meaning (never end on by/the/of/to/a/would), whole page shown
from its first word, **active word by colour only**, hard cuts between pages (≤ 3 f settle), hold a page through
pauses < 0.7 s, pages written by hand from `words.ts`, `.srt` uploaded too. Safe zones: no text above y 260, nothing
readable below y 1440, nothing at x > 890 when y > 900 (both apps' button rails) [house 03; src: Hopper, Kapwing,
Adobe Express — organic margins are unofficial and vary 220–270 px top, 250–670 px bottom].

What "premium" means here [src: Kapwing, captions.ai]: outline-and-highlight is now the platform default look, so the
style itself is not distinctive; restraint and typographic finish are. Sentence case (all-caps reads impersonal), one
weight, no per-word pop, no emoji, no rainbow highlights, consistent across the whole short.

### A. "Ink line" — house default (every short)
- Inter 800, 72 px (shrink to fit, min 56), sentence case, letter-spacing −0.5 %, tabular numerals.
- Fill: off-white; spoken word = full white or the short's *neutral* highlight; unspoken = 70 % (`capDim`).
- Edge: 8–10 px stroke in the scene's deepest tone with `paint-order: stroke fill`, plus a 0 4 12 shadow at 35 %.
  No box. `BandMask` dims art to 25 % behind the band so the stroke never fights detail.
- Entry: 3–5 f opacity + 10 px rise only when the page follows silence; otherwise hard cut.
- Use: always, unless B–D apply.

### B. "Key-term lift" — A plus one marked word per idea
- Same as A; the one technical noun per sentence (coil, field, microsecond) gets the **meaning colour** of its object
  and a 6 px underline that draws on in 10 f (`evolvePath`) as it is spoken. ≤ 1 per page, ≤ 1 per 3 s.
- Use: dense mechanism sections where the term is also drawn in the picture (same colour links word ↔ object).
- Avoid: marking adjectives or numbers; numbers are graphics in the title zone, not caption colour.

### C. "Hook headline" — the caption grown, 0–3 s only
- Same font, same band centre, 110–130 px, weight 900, up to 2 lines (line-height 1.02, tracking −2 %); steps down to A
  on the first sentence after the hook with a 12 f `io` scale (not a style swap) [house 06 Part 1 §6].
- Use: the hook sentence and one "big number" line per short, when the picture is simple behind it.
- Avoid: a second, different hook style elsewhere on screen; HIDE windows that switch systems.

### D. "Paper" — for archive / history / document worlds
- A serif with real italics (Source Serif 4 or Literata, OFL, via `@remotion/google-fonts`), 64–70 px, ink
  (#3B2F25) on the paper world, **no stroke**, a flat paper strip behind (radius 4, 6 % darker than the page) only if
  art passes under the band. Active word = ink, unspoken = 55 % ink.
- Use: only while the scene itself is paper/engraving (card short 1831 scene already switches theme `TH_PAPER`).
- Avoid: using serif for "elegance" on non-paper scenes; mixing D and A on one frame.

Never: word-by-word build in a centred auto-width line; per-word scale/bounce; boxes that resize; captions that
blink off in short pauses; two caption sizes in one sentence; captions under the right rail; the same word as caption
and label at once.

Typography for mobile (all text) [craft + src WCAG]: readable labels ≥ 40 px; titles 110–160 px; small caps labels
≥ 32 px with +6 % tracking; contrast ≥ 7:1 against what is behind (stroke counts); tabular figures for anything
changing; real symbols (µs, ×, −, °, en dash); no full stops at page ends (keep ? and …).

---

## 4. Backgrounds and environments that carry the story

A background is a **place with a light and a reason**, not a colour. The approved card short does this (night café,
pendant lamp, shelf of cups, wooden counter); extend the method:

1. **Choose the place from the story.** Where would the viewer meet this tech? (café counter for a card tap, bedside
   for Face ID, car dashboard for GPS.) The place is the hook's world and the loop's end frame.
2. **Plane stack (back → front), each a `plane()` depth:**
   `sky/wall (d 0.9)` → `far set (0.6–0.75: shelves, windows, skyline)` → `mid set (0.3–0.45: furniture, lamp)` →
   `stage (0: the surface the hero sits on + hero)` → `foreground (−0.2…−0.4: an out-of-focus edge: cup rim, plant
   leaf, cable)`, foreground only during moves, blurred 6–12 px, ≤ 15 % of the frame.
3. **Aerial perspective, flat style**: each plane further back loses 25–35 % contrast and shifts 10–20 % toward the
   background hue. Detail density also falls with depth (far: silhouettes; mid: shapes + one highlight; stage: full
   3-tone + texture).
4. **One key light, written once** (direction + colour) and used for every shadow, highlight edge and light pool.
   Light pools are **stepped flat ellipses** (2–3 steps, house `Cafe`), never blurred radial glows. A secondary cool
   fill only as a flat shadow tint.
5. **Value structure** (OKLCH L): background 0.08–0.20, mid set 0.20–0.35, hero 0.40–0.75, text 0.95. The hero is the
   brightest large shape in its plane; nothing in the back is brighter than the hero.
6. **Texture**: global grain (overlay, 0.08–0.12, re-seeded at 12 fps) kills banding that YouTube's re-encode
   otherwise brings back on dark gradients [src: Boris FX, ProVideo Coalition, Premiumbeat]; plus one material texture
   per world: paper fibre (1831), halftone dots for print, fine scanlines only on real screens. Export CRF ≤ 16.
7. **Set dressing that explains**: every prop is either the mechanism (terminal, coil), the scale reference (hand,
   cup), or the place cue (lamp). No random filler. Props near the hero echo its shape (circle near circle) to set up
   a match cut.
8. **Colour script before building** (one row per act): base hue, light colour, accent meanings, value key (dark/mid).
   Example (card short): café night (green-black, warm lamp) → x-ray (deep teal, cool) → field world (teal + lime) →
   1831 paper (sepia, ink) → field → café (loop). A change of world = a change in the script = a motivated transition.
9. **Interpolate colours in OKLCH** when a world changes colour over time (sRGB lerps go through grey) [src color-motion skill].
10. **Light can move once per scene** (a sweep when a door/torch opens, a lamp flicker on "power gone"); the world
    reacts (shadows lengthen, pools brighten). That is "background carrying the story".

---

## 5. Motivated transition library

Rule [src: School of Motion transitions, StudioBinder match cuts]: a transition needs a link between A and B (shape,
motion direction, word, or a physical object that wipes). It lands on a spoken word (cut frame = word start − 1…2 f).
One big transition per ~10 s; everything else is a hard cut with the camera already moving. Sound: one SFX per
transition, synced ±2 f.

| Transition | Motivation | Length | Implementation (installed tools only) |
|---|---|---|---|
| **Match cut (shape)** | A and B share a shape (card → loop, dot → ring, Earth → clock) | 0 f | Lock screen position ±20 px and size ±5 %: aim camera B so its hero lands where A's was (`aim()` in card/scenes.tsx); B continues A's motion direction. |
| **Match cut (motion)** | Something keeps moving (pulse, card swing) | 0 f | Same direction and speed across the cut; `Blur` on both sides. |
| **Shape morph** | One thing becomes another *because the voice says so* | 24–36 f | `interpolatePath(k, dA, dB)` from `@remotion/paths`; paths with similar segment counts; check middle frames. |
| **Iris / mask from object** | Enter the world inside an object (screen, lens, slot) | 30–42 f | `clipPath` circle at the object's screen point; radius grows exponentially r0→cover. |
| **X-ray / scanner wipe** | Seeing inside | 30–42 f | House `Wipe`: a physical edge (torch beam, scanner bar) leads; 3–6 px light edge, no glow. |
| **Zoom-through** | Going into the next scale | 36–60 f | Exponential zoom into an aperture; swap when it covers the frame; B arrives still zooming (`snap`). |
| **Page turn** | Time/document shift (history, a record) | 30–36 f | House `Turn`, upgraded below. |
| **Whip pan** | Change of place on "but"/"so" | 12–20 f | Camera x on `whipIn` to peak, cut, B enters on `snap` same direction; directional blur. |
| **Light cut** | Power on/off, wake, gone | 6–12 f | The scene's key light changes; the cut hides in the brightness change. |

Sketches:

```tsx
// Iris / zoom-through (shared maths): aperture at world (ax, ay) radius r0 (screen px at zoom 1)
const cover = Math.hypot(540, 960) * 1.05;
const k = E.whipIn(seg(t, t0, t0 + 0.7));
const Z = Math.pow(cover / r0, k);            // exponential: constant perceived speed
// zoom-through: camera zoom = Z centred on the aperture; render B *under* A clipped to the aperture circle
// (r = r0 * Z) so B is visible through the hole before the swap at Z >= cover / r0.
// iris: keep the camera, grow only the circle: <clipPath id={`iris${sub ?? 0}`}><circle cx={sx} cy={sy} r={r0 * Z} /></clipPath>

// Whip: A leaves, B arrives, cut at tc (the word). D = 900 px of travel each side.
const whipX = (t: number) => t < tc
  ? kf(t, [{ t: tc - 0.18, v: 0 }, { t: tc, v: -900, ease: E.whipIn }])   // scene A slides out
  : kf(t, [{ t: tc, v: 900 }, { t: tc + 0.22, v: 0, ease: E.snap }]);     // scene B slides in, same direction
const v = Math.min(48 / 0.45, Math.abs(whipX(t) - whipX(t - 1 / 60)));  // px/frame; clamped (the cut frame jumps)
// <filter id={`wb${sub}`}><feGaussianBlur stdDeviation={`${Math.min(48, v * 0.45)} 0`} /></filter>

// Shape morph: the GPS dot spreads into a ring as the voice says "spreads out"
import { interpolatePath } from "@remotion/paths";
const d = interpolatePath(E.io(seg(t, T.spreads, T.spreads + 0.5)), DOT_D, RING_D);
```

Page turn upgrade (keep the house `Turn` clip, add three things so it reads as paper, not a diagonal wipe):
1. Edge angle eases 16° → 24° during the turn (a real page rotates as it curls).
2. The curl strip gets a 3-step flat shading (light at the fold, darker at the lip) and its width breathes
   `60 + 50·sin(πk)` px.
3. A soft cast shadow on the *under* page beside the edge, width `40·sin(πk)` px at 18 % — paper lifts, then lands.

---

## 6. Per-shot craft checklist (critic grades 1–10)

Grade each shot on contact sheets at phone size (every 0.25 s for the hook, every 1 s after) plus the in/hold/out
frames. Anchors: **4** = generic/template, **7** = clean and correct, **10** = could only belong to this idea and feels
hand-animated. Pass: every item ≥ 7, average ≥ 8. Any item ≤ 4 = rebuild the shot.

| # | Criterion | 4 looks like | 10 looks like |
|---|---|---|---|
| 1 | **Idea clarity** | Picture illustrates a noun | Mute viewer understands the mechanism from the picture alone |
| 2 | **Composition** | Centred, small hero, dead space | Hero on a third, ≥ 25–40 % height, clear hierarchy, safe zones clean |
| 3 | **Depth** | One flat plane, sticker objects | 4–6 planes, aerial perspective, contact + cast shadows, visible parallax |
| 4 | **Camera** | Slow zoom or static | Motivated move on an arc, already moving after the cut, lands then drifts |
| 5 | **Easing & spacing** | Linear or one curve everywhere | Curves by role; joins match speed; durations scale with size/distance |
| 6 | **Overlap & secondary** | Object moves as one block | Parts trail 2–6 f, shadow and label follow, causal stagger |
| 7 | **Timing to voice** | Visuals early/late, spoilers | Every change on its word (−3…0 f), holds long enough to read |
| 8 | **Transition** | Dissolve/random wipe or none | Motivated match/mask/page/whip on a spoken word, with SFX |
| 9 | **Light & colour** | Glow, random accents, flat fills | One key light, 3-tone shading, accents = meaning, value hierarchy |
| 10 | **Texture & finish** | Banding or static grain, aliasing | Grain on twos, material texture, motion blur only on fast frames |
| 11 | **Type & captions** | Multiple styles, jitter, small labels | One system, fixed band, colour-only active word, no redundant text |
| 12 | **Restraint** | Decoration: particles, pulses, pops | Every moving thing carries meaning; one wow per scene max |

Automatable checks (cheap scripts, run before the critic): no `interpolate(` without `easing`; no `spring(` without a
preset; no `Math.random`/`Date`; ids inside `Blur` samples suffixed; caption pages ≤ 20 chars and not ending on a
function word; text bounding boxes inside the safe zones on sampled frames; max camera speed per frame vs blur on.

---

## 7. Skill consolidation advice

Contradictions found between the listed skills (resolve in the kit, do not leave both rules loaded):

| Topic | Says A | Says B | Kit rule |
|---|---|---|---|
| Glow | remotion-motion-graphics: "glow on the hero element" | cinematic-camera / motion-graphics: glow is a hard failure | Banned (owner rule) |
| Background | remotion-motion-graphics: "background mesh" in every scene; motion-background: CSS mesh/aurora | owner: gradient mush is generic | Place + light + set (§4) |
| Holds | remotion-mg design rules: "complete stillness" | decoded/05: nothing static > 1.5 s; art-direction: ≥ 0.3 s rest | Hero holds, world drifts (§1.5) |
| Springs | remotion-mg: "every entrance prefers spring()" (default = 16 % bounce) | art-direction: no overshoot on serious content | Presets only (§1.3) |
| Stagger | remotion-mg: "nothing enters simultaneously" | captions: whole page at once | Stagger objects, never caption words |
| Surface / format | cinematic-camera + motion-graphics: ask 4:3 vs 9:16, default warm light, "never silently dark" | Decoded: 9:16 always, colour script per short | Colour script decides; skip that intake |
| Camera timing | cinematic-camera: moves 14–24 frames (30 fps world) | 05: push-ins 2–4 s | §1.1 table at 60 fps |
| Whips | cinematic-camera: "prefer smooth travel over frantic whips"; rejected-patterns: whips are decoration | owner wants real camera moves incl. whips | Whips allowed only when motivated (§5) |
| fps | remotion-mg: 30 default | 60 fps | 60 |
| Stills | remotion-mg: Ken Burns on every still | rejected-patterns: slow zoom as the only idea | Camera plan, not Ken Burns |
| Captions | remotion-captions: install Basic Captions element | house `Captions.tsx` | House captions (§3) |

Recommendation:
- **Keep as kit core (rewrite into one `motion-craft` kit file):** `animation-principles` (principles, curve library,
  duration scaling; drop web-UI hover/modal tables) + `motion-art-direction` (motion-language spec, hero/support/
  texture, restraint, one wow; drop "personality" defaults that allow 10–30 % overshoot). Merge both with §1 here.
- **Merge into a kit `camera-and-composition` file:** `cinematic-camera` (keep "one world bigger than the viewport",
  "camera moves to the next action, action completes during the hold", first-pass rejection questions; drop the intake
  gate, warm-light fallback and GitHub gallery dependency) + `shot-composition` (keep thirds, hierarchy order size >
  contrast > colour > position, enter/exit directions; drop 12-column 16:9 mastering).
- **Merge into a kit `type-and-captions` file:** `kinetic-typography` (keep mask/clip reveals, stagger numbers, variable
  weight; drop the HTML/CSS-keyframe freeze harness: CSS animations are not frame-driven in Remotion) + house caption
  rules + §3. `remotion-captions`: keep only transcription/SRT import notes; drop Basic Captions.
- **Keep, trimmed:** `color-motion` (OKLCH palettes and interpolation, grain-for-banding; drop mesh-gradient recipes);
  `remotion-motion-graphics` (keep the render → extract → look → fix loop, clamp rules, no-emoji rule, px-not-em spacing;
  drop palettes, glow, mesh, Ken Burns, 30 fps, "breathing").
- **Keep only the critic parts of `motion-graphics`:** `rejected-patterns.md` and the 0–10 JSON scoring idea feed §6;
  the SaaS intake, logo library and `promptible-gate.mjs` build gate do not fit faceless science shorts.
- **Use narrowly:** `beat-sync-editing` only for the music bed (frames_per_beat, cut on action, match direction/velocity);
  Decoded is voice-first, so cuts follow words, not bars.
- **Drop from this kit:** `motion-background` (CSS keyframes, mesh/aurora/constellation, reduced-motion: web-page
  ambient backgrounds, the exact generic look), `pixelfx` (pixel-art game effects).

---

## 8. Short version for the kit loader (12 rules)
1. Write the camera plan and colour script before code; every beat names its motivated transition or "hard cut".
2. Import `motion-kit.ts`; no raw linear lerps on discrete moves, no default `spring()`.
3. Five curves (`out/snap/in/io/whipIn`) + step; durations from the 60 fps table, quantised to 6 f.
4. Overshoot budget: text 0 %, chips ≤ 3 %, objects ≤ 7 %, rigid devices lean instead of bouncing.
5. Causal stagger from the source; parts trail 2–6 f; arcs for organic travel.
6. Hero holds ≥ 0.8 s; the world drifts with noise; nothing frozen > 1.5 s.
7. 4–6 parallax planes via `plane(cam, d)`; camera travels on arcs; already moving after cuts.
8. Motion blur (`Blur`) on frames > 30 px/frame only; suffix ids per sample.
9. Backgrounds are places with one key light, stepped pools, aerial perspective, story props; grain on twos.
10. Captions: system A by default, B/C/D only in their slots; fixed band y 1150; colour-only active word.
11. Transitions: match / morph / iris / x-ray / zoom-through / page turn / whip / light cut, on words, ≤ 1 big per 10 s.
12. Grade every shot on the 12-item checklist; ≤ 4 anywhere means rebuild, not polish.

---

## 9. Sources
Remotion docs:
- spring() config and defaults — https://www.remotion.dev/docs/spring
- noise2D — https://www.remotion.dev/docs/noise/noise-2d
- @remotion/paths (evolvePath, getPointAtLength, getTangentAtLength, interpolatePath) — https://www.remotion.dev/docs/paths/
- Custom transition presentations — https://www.remotion.dev/docs/transitions/presentations/custom
- @remotion/transitions overview — https://www.remotion.dev/docs/transitions
- CameraMotionBlur (shutterAngle 180, samples 10, colour caveat) — https://www.remotion.dev/docs/motion-blur/camera-motion-blur
- Trail — https://www.remotion.dev/docs/motion-blur/trail
- @remotion/shapes (MIT, separate install) — https://www.remotion.dev/docs/shapes/

Animation craft:
- Speed graph, influence per keyframe side, holds — https://www.nobledesktop.com/learn/after-effects/speed-graph
- Custom easing with value/speed graphs — https://www.graduateschool.edu/learn/after-effects/mastering-custom-easing
- Follow-through / overlapping action — https://www.schoolofmotion.com/blog/follow-through-tutorial
- Automatic follow-through (offset) — https://www.schoolofmotion.com/blog/automatic-follow-through-after-effects
- Follow-through and overlap explained — https://rebusfarm.net/blog/follow-through-and-overlapping-action-the-animation-principle-that-prevents-stiff-motion
- Material motion: duration and easing (enter decelerates, exit accelerates) — https://m1.material.io/motion/duration-easing.html

Transitions:
- Six essential motion design transitions — https://www.schoolofmotion.com/blog/six-essential-motion-design-transitions-tutorial
- Match cut types (graphic, action, sound) — https://www.studiobinder.com/blog/match-cuts-types-of-cuts/
- Whip pan: same direction and speed — https://nofilmschool.com/how-to-do-a-whip-pan
- Mask transitions — https://epidemicsound.com/blog/two-in-camera-transitions-you-need-to-know

Explainer clarity and generic-look critique:
- Motion graphics that communicate (one idea per scene, labels with their object) — https://www.designer-daily.com/motion-graphics-that-actually-communicate-lessons-from-explainer-videos-213110
- Explainer videos in science communication — https://www.tc.columbia.edu/digitalfuturesinstitute/dfi-working-papers/explainer-videos/
- AI slop in design (uniform fade-ins, same timing) — https://venngage.com/blog/ai-slop-in-design/
- Spotting AI defaults — https://world.hey.com/kostac/spot-the-slop-a-ui-designer-s-guide-to-fixing-ai-defaults-4c448c9c
- Trends creatives are over in 2026 (motion that says little) — https://www.creativeboom.com/insight/10-trends-creatives-are-so-over-in-2026/

Captions, safe zones, type:
- Caption styles guide (outline + highlight is the default look; avoid all caps) — https://www.kapwing.com/resources/social-media-captions-styles-a-complete-guide/
- Caption styles by platform — https://captions.ai/help/guides/engagement/caption-styles-by-platform.md
- Shorts caption best practices — https://www.opus.pro/blog/youtube-shorts-caption-subtitle-best-practices
- Reels size and safe zones 2026 — https://www.hopperhq.com/blog/instagram-reel-size/
- Reels safe zone template — https://www.kapwing.com/video-editor/instagram-reels/safe-zone
- Adobe Express social safe zones — https://helpx.adobe.com/express/web/publish-and-share/share-to-social-media/optimize-your-design-for-social-media-using-social-safezones.html
- WCAG contrast (enhanced, 7:1) — https://www.w3.org/WAI/WCAG22/Understanding/contrast-enhanced.html

Texture / banding:
- Handling banding (platform re-encode brings it back) — https://borisfx.com/blog/learn-how-to-handle-banding-in-video/
- Remove banding (grain/dither) — https://www.provideocoalition.com/remove-banding-in-after-effects/
- Debanding test incl. YouTube — https://www.premiumbeat.com/blog/debanding-footage-davinci-resolve

Internal: `channel-system/decoded/research/03-retention-captions.md`, `05-motion-craft.md`, `06-critic-v3.md`;
`remotion/src/shorts/card/*`, `faceid/*`, `gps5/core.ts`, `gps6/core.ts`, `gps6/fx.tsx`, `lib/motion.ts`;
skills listed in §7.
