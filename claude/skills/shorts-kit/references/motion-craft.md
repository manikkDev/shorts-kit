# Motion craft: the motion language, camera, transitions, anti-slop

Stage 10 (build) of `workflow.md`, and every motion decision in `PLAN.md`. Every number that the house owns
(curves, springs, overshoot, holds, camera beats, depth, blur, stagger) is in house-numbers ("Motion"); this
file says how to use them. Code: `template/remotion/src/lib/motion-kit.ts`. Grading: `review.md`.

Domain skills (this file wins on conflict): animation-principles (principles, speed graph), cinematic-camera
(one world, camera moves to the next action; skip its intake and its 30 fps camera timings), remotion-best-practices.

---

## 0. Rule zero: name the curve and the duration, never an adjective

Generic motion comes from how motion is described, not from the tool (research/01 §1.3 J). In `PLAN.md`, in
code comments, in critic notes and in fixes, write the spec:

- Bad: "the card slides in smoothly", "a snappy pop", "make it more dynamic".
- Good: "card: `out`, 30 f, y +240 → 0, from the slot edge; shadow `follow` 2 f; lands on 'tap' −3 f".
- Banned words in a motion spec: smooth(ly), snappy, dynamic, punchy, nice(ly), gentle, elegant, organic,
  seamless, cinematic. Each one hides a missing curve, duration or property range.

A spec line has: **element · curve or spring preset · duration in frames · properties with start → end ·
cause (where it comes from) · the word it lands on.**

## 1. Curves: one vocabulary, a role each

Use only the house curves (house-numbers "Curves"), by name from motion-kit: `out`, `snap`, `in`, `io`,
`whipIn`, `step`. A sixth curve needs a written reason in `PLAN.md`.

| Role | Curve | Why |
|---|---|---|
| Entrance, landing | `out` | arrives with energy, brakes into place |
| Arrival right after a cut, a fact that "clicks", crash zoom | `snap` | already fast on its first frame, so the cut feels continuous |
| Exit | `in` | leaves with intent; exits run 30–40 % shorter than the matching entrance |
| Anything that moves and stays on screen; every camera move | `io` | slow both ends, fastest in the middle |
| Into a whip, a zoom-through, a page edge leaving | `whipIn` | accelerates hard to the cut |
| Holds, digital displays, texture on twos | `step` | value jumps at the next key |
| Constant phenomena only (conveyor, rpm, flowing dashes) | linear | `// linear-ok: <reason>` on the line |

Think in the **speed graph**, not the value graph (research/01 §1.3 G): an entrance is fastest at its start,
an exit at its end, a move in the middle. A flat speed graph is the robotic look.

## 2. Durations at 60 fps

The grid is the house time grid (base unit, 6 f quantise). Durations scale with size and distance:
`d ≈ d0 · √(distance / d0_distance)` (24 f for 200 px ⇒ about 48 f for 800 px). At least 3 distinct durations
per scene.

| Event | Frames | Curve |
|---|---|---|
| Micro state change (tick, chip lights, a digit) | 6–12 | `snap` or `step` |
| Small element in / out (label, icon, pip) | 18–24 in / 12–18 out | `out` / `in` |
| Object enters the set (prop, device, card) | 24–36 | `out` or `springPreset('smooth')` |
| Hero arrival, big type | 30–48 | `snap` or `springPreset('heavy')` |
| Leader line draws, then its label lands | 12, label 6 f after the line | `out` |
| Reframe (small camera correction) | 36–72 | `io` |
| Push / pull / arc / crane | house "Camera" range | `io`; `out` if entering after a cut |
| Snap zoom, crash punch | 12–18 | `snap` |
| Shape morph | 24–36 | `io` |
| Readable hold after a move lands | house "Holds" | micro-drift only |

Reading time on screen for any text: at least words ÷ 3 + 0.5 s (research/04 §1.5).

## 3. Springs

- Springs only through `springPreset(name)` with the house presets (house-numbers "Springs"). Remotion's default
  `spring()` config is banned (it overshoots far past the budget).
- `snappy` for pips, chips, highlight bars · `smooth` for objects, panels, camera reframes · `heavy` for big type,
  hero lockups, devices · `lively` for the ONE landing per scene that should feel physical.
- Use a spring when the landing should feel physical; use a curve when the move must hit an exact frame.
- The kit's springs are closed-form and work at sub-frame times, so `MotionBlur` can sample them.

## 4. Overshoot budget

House budget per class (house-numbers "Overshoot"): text none, chips small, objects moderate, rigid devices none.
- Rigid things (phone, card, chip, terminal) show weight by **leaning** into the travel direction and settling
  back, not by scaling past 1.
- The house `pop` look (overshooting bezier on a small item) is for at most 3 small things per short.
- Quantities never overshoot: a number arrives on its word and holds.

## 5. Keyframe discipline

- Write keys with `kf` / `track`: per-segment easing, the curve named on the key it eases into.
- **≤ 4 keys per property per move** (house): 2 = simple move, 3 = move + settle or hold, 4 = anticipate, go,
  overshoot, settle. Needing more means it is two moves.
- **Properties do not share start and end frames** (research/01 §1.3 C): position leads; opacity is done by
  40 % of the move; scale settles 2–4 f after position; a colour settle finishes last.
- **Matching-speed joins.** When two moves on one property meet at a key, the speed at the key must match: either
  both sides reach zero (a real hold between them) or the outgoing segment starts at the incoming speed (one `io`
  across both, or `in` into `out`). Two separate lerps stitched together = a visible kink.
- **Free arcs:** put X and Y on different curves (X on `io`, Y on `out`) and a straight diagonal becomes a natural
  arc. For designed paths use `arc`.
- No `interpolate()` without an easing; no raw `Easing.bezier(` outside `motion-kit.ts`; no `Math.random`,
  `Date` or wall-clock time anywhere (determinism and the `MotionBlur` sampler both need pure functions of `t`).

## 6. The principles, for flat 2.5D art

| Principle | Rule | Kit |
|---|---|---|
| Anticipation | big moves only: a small opposite dip (a few % of the travel) over about 6 f, released so the move reads ON the word | `anticipate`, started one wind-up before the word |
| Follow-through / overlap | the body leads; attached parts trail: contact shadow 1–2 f (size and opacity follow height), label 4–6 f, leader line before label | `follow` |
| Arcs | anything organic, thrown or flying travels on an arc (bow 10–25 % of the distance); only mechanical things (rails, sliders, cursors on UI) go straight | `arc(...)` |
| Squash / stretch | soft things only (drops, dots, blobs): volume-preserving, small, for about 6 f on impact; rigid objects never squash | scale x/y pair |
| Land, then react | every accelerating arrival ends in a reaction within 0–2 f: squash (soft) or lean (rigid), a ripple or a nudge, and its one sound | `follow` + sound cue |
| Holds | hold → move → hold. Hero holds still after landing (house "Holds"); the WORLD never freezes (camera drift + parallax or the mechanism running); nothing fully static past the house limit | `noiseDrift` on the camera |
| After a hit | the house quiet window of no new primary motion, so the hit registers | - |
| Causal stagger | items start when the cause reaches them: delay = distance from the source ÷ the house stagger speed (ripple from the coil, tap point, satellite). Reading-order stagger only for lists, at the house list values | - |
| 1/3 rule | at most about a third of the elements in primary motion at once; one hero move per beat | - |
| Text while read | text never moves while it is read: labels may drift with the world, never re-centre | - |

## 7. Camera

**The 2.5D rig.** One camera, many planes: `camera` gives the camera state at `t`, then each layer sits in
`<g transform={plane(cam, d)}>`. Depth `d`: 0 = focus plane (the hero), 0.3–0.8 = background, 1 = sky (never
moves), negative = foreground (faster than the camera, blurred). Plane stack and what lives where:
`art-direction.md` §4. One transform for all layers = no parallax = a flat picture being scaled (research/04 §0).

**Rules:**
1. **Write the camera plan before code:** the house number of camera beats per short, one row per beat in the
   shot table (word time, framing, move, transition). At least 3 move types per short (push, pull-out, arc,
   crane, whip, rack, follow).
2. **The camera moves to the change.** It travels to where the next thing happens and arrives as it happens;
   the action completes during the hold. Never empty travel before the action.
3. **Travel on arcs.** Any camera move over about 300 px goes on `arc()`, never a straight lerp.
4. **Already moving after a cut.** The new shot starts on `out`/`snap`, never from rest (research/05 §1.3).
5. **Always alive.** `noiseDrift` on x, y, a hair of zoom and roll, every shot; small amplitude, low frequency.
   Never a sine "breathing" scale on objects.
6. **Vertical moves read stronger** in 9:16: a crane covers the tall axis.
7. **One intent per move.** Push OR arc OR crane per beat; push + pan + roll at once reads as chaos.
8. **Impact shake** only on the planned hits (≤ 2 per short): a decaying shake built on `noiseDrift` with its own
   seed per hit, so no two shakes match. Periodic `sin()` shake is banned.

| Move | Use for | Frames | Curve |
|---|---|---|---|
| Push-in | "this matters", focus | house push range | `io` (`out` after a cut) |
| Pull-out | reveal context, scale, payoff | house push range | `io` |
| Arc / orbit reveal | show form, keep a hold alive | house push range | `io` |
| Crane | rise over a horizon, vertical reveal | house push range | `io` |
| Reframe | small correction to the next subject | 36–72 | `io` or `smooth` |
| Rack focus | move attention without a cut | 24–48, lands ±3 f of the noun | `io` |
| Follow | keep a moving subject framed, slight lag | the subject's move | `follow` |
| Dolly zoom | "the world shifts" (rare) | 90–180 | `io` |
| Scale dive | planet → object → part | exponential zoom, constant per ×10 | log space |

## 8. Motivated transition library

A transition needs a link between A and B: a shape, a motion direction, a word, or a physical thing that wipes
(research/04 §5). It lands on a spoken word (cut frame = word start − 1…2 f), at the house rate of big
transitions; everything else is a hard cut with the camera already moving. One SFX per transition, synced ±2 f.

| Transition | Motivation (A → B) | Frames | How (installed tools only) |
|---|---|---|---|
| Match cut, shape | A and B share a shape (card → loop, dot → ring) | 0 | lock screen position and size of A's hero; aim camera B so its hero lands there; B continues A's direction |
| Match cut, motion | something keeps moving (pulse, swing) | 0 | same direction and speed across the cut; `MotionBlur` both sides |
| Shape morph | one thing becomes another because the voice says so | 24–36 | `interpolatePath` (`@remotion/paths`), similar segment counts; check the middle frames |
| Iris / mask from an object | enter the world inside a screen, lens, slot | 30–42 | `clipPath` circle at the object's screen point; radius grows exponentially to cover |
| X-ray / scanner wipe | seeing inside | 30–42 | a physical edge (torch beam, scanner bar) leads; thin light edge, no glow |
| Zoom-through | going into the next scale | 36–60 | `whipIn` into the aperture, swap when it covers the frame, B arrives on `snap` still zooming |
| Page turn | time or document shift (history, a record) | 30–36 | edge angle eases during the turn; 3-step shaded curl; soft cast shadow on the under page |
| Whip pan | change of place on a "but / so" line | 12–18 total | camera x `whipIn` to peak, cut, B enters on `snap` in the same direction; directional blur |
| Light cut | power on/off, wake, gone | 6–12 | the key light changes; the cut hides in the brightness change |

Never: dissolves/cross-fades between scenes, random wipes (star, spin, cube, glitch), decorative light sweeps,
whips that change nothing. Plan at least one match cut or morph per short in the storyboard.

## 9. Motion blur

- Blur only fast frames: above the house speed threshold (house-numbers "Motion blur"). Static and slow frames
  stay sharp.
- `<MotionBlur>` samples the scene at sub-frame times (the scene is a pure function of `t`). Each sample must
  paint an opaque full frame; any `id` that depends on `t` (`clipPath`, `mask`, gradient) gets the sample index
  as a suffix, or every sample shares sample 0's clip. Cost is × samples, so switch it on per frame by speed.
- Single whipping group, axis-aligned: a horizontal `feGaussianBlur` scaled by speed is the cheap option.
- Never wrap a `ThreeCanvas` in a sampled blur component (one GL context per sample); 3D blur is accumulated
  inside the canvas (research/05 §1.7).

## 10. Anti-slop catalogue (the generic tells, with the fix)

Sources: research/04 §2, research/01 §1.2–1.3, research/02 B5, motion-graphics rejected patterns. The critic
checks this list (`review.md`).

**Timing and easing**
| Tell | Fix |
|---|---|
| Everything fades in (opacity only) | entrances move 2–3 properties tied to the cause (from the source + opacity + scale or clip); lone fades only for captions |
| Linear starts and stops | house curves only; lint for `interpolate(` without easing |
| Uniform timing (every element the same length) | durations from §2 by size and distance; ≥ 3 distinct per scene |
| Default `spring()` bounce on serious content | `springPreset` only; text has no overshoot |
| Same pop on every element | pop on ≤ 3 small items per short; objects enter from where they come from (slot, hand, wire, edge) |
| Stagger in DOM order | causal stagger from the source |
| Everything moves at once | 1/3 rule; one hero move per beat |
| Sine "breathing" scale on idle things | idle = camera `noiseDrift` or the mechanism running; objects stay still |
| Properties start and stop on the same frame | offset per §5 |
| Arrivals with no reaction | land, then react (§6) + its one sound |
| Fast moves strobe / blur everywhere | `MotionBlur` only above the house threshold |

**Camera and transitions**
| Tell | Fix |
|---|---|
| Slow zoom (Ken Burns) as the only camera idea | camera plan with the house beat count; ≥ 3 move types |
| Straight camera lerps; a new shot starts from rest | `arc()` travel; `out`/`snap` after every cut |
| One transform for all layers | `plane(cam, d)` per layer |
| Periodic shake, shake on many beats | seeded decaying shake, ≤ 2 hits per short |
| Dissolves, random wipes | §8 library on a spoken word, else a hard cut |
| Decorative whips and light sweeps | whip only to change place on a "but/so" line; a sweep only as a real light passing |
| Empty travel before the action | the camera arrives as the action happens |
| Fade from black, end card, fake Follow button | frame 0 already moving; last frame matches frame 0 |

**World, light and colour**
| Tell | Fix |
|---|---|
| Gradient blob, mesh, aurora, particle-constellation background | a place: wall, floor, light pool, story props (`art-direction.md` §3) |
| Floating glass card in a dark void | information on objects in the world, or a flat panel anchored to an edge; no `backdrop-filter` |
| Glow, neon edges, bloom, coloured shadows, cyan-purple | banned; emphasis by value, size, a thin light edge, a flat highlight shape |
| Filler particles, bokeh, sparkles | particles only when they ARE the mechanism (field lines, signal packets, dust in a beam) |
| Pure black ground, pure white text | hued dark ground; off-white or ink text |
| Rainbow accents, accent without meaning | colour = meaning table, ≤ 3 accents |
| One drop shadow on everything | contact shadow + cast shadow away from the one key light |
| Flat single-fill stickers; primitives in close-up | 3 tones + light edge; 3 detail scales in close-ups |
| Centred, small hero, dead space | hero on a third, house hero size, lower half designed |
| Long 2D cards over a dimmed world | cards short, world stays bright, diagrams happen in the world |
| Static grain, or no grain (banding) | grain re-seeded on a stepped clock |

**Text, numbers and proof**
| Tell | Fix |
|---|---|
| Captions bounce or pop word by word; auto-width pill jitter | `captions.md`: whole page at once, colour-only active word, fixed band |
| Many type styles in the first seconds | one caption system + one title style per short |
| Every number counts up, slot-machine digits | count only when counting IS the idea; else the number arrives on its word |
| Fake HUD, mono micro-labels, status pills | delete; labels at the house readable size, only with new information |
| A label repeating the caption | one text per idea |
| Emoji or mixed icon sets | icons drawn in theme colours, one stroke width, one set per short |
| Text before its word | onset = word start −2…3 f, never earlier (no-spoiler rule) |
| Receipt, dossier, clipboard, barcode, rubber stamp, certificate, ticket props | delete; show the real mechanism |
| Fake dashboard, invented UI, invented numbers or proof | real UI rebuilt from evidence, numbers from `facts.md` only |
| Redrawn or approximated logo; screenshot logo with a baked background | the real asset, or no logo (`assets.md`) |

## Traps
- Copying 30 fps timings from a domain skill: every frame count here is at 60 fps.
- Hand-stitching `lerp(…, io(…))` chains: the joins kink. Use `kf`/`track`.
- A spring tuned "by feel" outside the presets: it drifts past the overshoot budget.
- `MotionBlur` around a scene with an un-suffixed `clipPath`: every sample shows the first sample's clip.
- Shaking position on a far scene (nothing moves): shake the camera rotation slightly instead.
- A transition chosen because it looks cool, with no shape, motion or word linking A and B.
- "It is a hold, so nothing moves": the hero holds, the world drifts.
- Writing "smooth" in a fix note: the builder will guess. Name the curve and frames.

## Verify before you move on (per shot group)
- [ ] Every move in the code uses a house curve or `springPreset`; lint clean (`review.md` §5).
- [ ] At least 3 distinct durations per scene; exits shorter than entrances.
- [ ] ≤ 4 keys per property per move; joins match speed; properties offset.
- [ ] Organic travel on arcs; parts trail with `follow`; arrivals land and react.
- [ ] Hero holds after landing; the world drifts; nothing static past the house limit.
- [ ] Camera: planes on `plane(cam, d)`, arcs, already moving after cuts, beat count on plan.
- [ ] Each big transition is from §8, on a spoken word, with one SFX; the rest are hard cuts.
- [ ] Blur only on frames above the threshold; ids suffixed per sample.
- [ ] Anti-slop catalogue: none of the tells on the in/hold/out stills.
