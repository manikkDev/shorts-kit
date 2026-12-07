# Art direction: look, world, colour, composition, PLAN.md, style frames

Stage 8 (PLAN) and stage 9 (style frames) of `workflow.md`. Read this before you write `PLAN.md`, before you draw
the first frame, and before any restyle. Every number lives in `house-numbers.md`; this file links to it.
Motion rules live in `motion-craft.md`, caption rules in `captions.md`, grading in `review.md`.

Why this file exists: the owner's main complaint is "generic" (research/02 A2, B5). Rule-following output still
read as "made in a hurry" (research/02 M2). The fix is a written direction per short: a named look, a colour
script, a world that is a real place, a camera plan and style frames, all approved before the build.

Domain skills (load after this file, this file wins on conflict): motion-art-direction (brief + restraint),
color-motion (OKLCH, banding), shot-composition (thirds, hierarchy), cinematic-camera (one world bigger than the
frame; skip its intake questions and its warm-light default: the colour script decides).

---

## 1. The direction in one page (write it first)

Fill these seven lines at the top of `PLAN.md` before anything else. If a line has no answer, the short is not
ready to plan.

| Line | What to write | Example (Decoded, bank card) |
|---|---|---|
| Look name | 2–3 words, a place + a time or material | "Copper After Hours" |
| Reference mood | 1–3 references + the ONE thing to borrow from each | approved Face ID short: 3-tone flat shading; a late-night café photo: warm pool on dark wood |
| One picture | the single image a viewer remembers | energy travelling from the machine into a hidden wire |
| Mood words | exactly 3 adjectives; they settle every later choice | "quiet, precise, warm" |
| World | the place where the viewer meets this tech | café counter at night |
| Loop | how the last frame becomes frame 0 | hand moving the card toward the machine |
| Differs from last 3 | opener, base hue, world, signature transition | GPS = space navy, Face ID = plum bedroom → green-graphite café |

Rules:
- The 3 mood words rule out options for you. "Precise" bans bounce; "warm" bans cold linear snaps.
- The reference mood names what to borrow (shading, light, camera grammar), never "make it like X".
- Never name the people behind a reference in any file. Name the file or the short.

## 2. Colour script (colour = meaning)

A colour script is one row per act of the short. It is written before any code and every frame obeys it.

| Column | Meaning |
|---|---|
| Act / time | the beat range on real word times |
| World | the place (counter, inside the card, field, 1831 paper) |
| Base hue + value key | the dark ground hue and whether the act is dark-key or mid-key |
| Key light | direction + colour of the one light |
| Accents and their jobs | ≤ 3 accents per short; each accent = one meaning, never decoration |

Rules:
1. **One meaning per accent, all short long.** Write it as a table ("lime = magnetic field", "yellow = power",
   "red = power gone"). A colour used for two meanings is a defect (research/02 L2: cyan meant "signal" and
   "slower" at once in GPS v3).
2. **Caption highlight is not an accent.** It uses the channel's neutral highlight (`captions.md` §1), so the
   accents stay free for the picture.
3. **A change of world is a change of colour script row**, and a change of row needs a motivated transition
   (`motion-craft.md` §8). No row change without a transition, no big transition without a row change.
4. **Value hierarchy** (OKLCH lightness, research/04 §4.5): background darkest, mid set darker than the hero, the
   hero the brightest large shape in its plane, text brightest. Nothing in the back is brighter than the hero.
5. **No pure black, no pure white.** Dark grounds carry a hue; text is an off-white or ink tone.
6. **Interpolate colour in OKLCH** when a world shifts colour over time (sRGB lerps pass through grey;
   color-motion skill).
7. **Banned outright:** glow, neon edges, bloom, coloured shadows, gradient blobs/mesh/aurora, cyan-purple
   gradients, glass panels with `backdrop-filter` (owner rule; research/04 §2 #8–#10).
8. **Bright enough.** Dark worlds still keep the hero and the world readable; a dimmed world behind cards for long
   stretches is a defect (research/02 M7). Dark-key ≠ muddy (research/02 L3).

## 3. The world is a PLACE, not a background

A background is a place with a light and a reason (research/04 §4). Build it in this order.

1. **Pick the place from the story.** Where does the viewer meet this tech? Café counter for a card tap, bedside
   for Face ID, car dashboard for GPS. The place is the hook's world and the loop's last frame.
2. **One key light, written once** (direction + colour) in `PLAN.md`. Every shadow, highlight edge and light pool
   uses it. A cool fill exists only as a flat shadow tint. If something is bright, it is a light source, a screen
   or a reflection, never "glow".
3. **Stepped light pools.** Light on a surface is 2–3 flat stepped ellipses (darker outward), never a blurred
   radial gradient. The light can change once per scene for a story reason (torch on, power gone); the world
   reacts (pools brighten, shadows lengthen). That is a background carrying the story.
4. **Aerial perspective, flat style.** Each plane further back loses contrast, shifts toward the ground hue and
   loses detail: far = silhouettes, mid = shapes + one highlight, stage = full 3-tone shading + texture.
5. **Story props only.** Every prop is the mechanism (terminal, coil), the scale reference (hand, cup) or the
   place cue (lamp). No filler. Props near the hero echo its shape (circle near circle) to set up a match cut.
6. **Objects are drawn with care.** 3 tones per object (base, shadow, light) + a light edge from the key light;
   contact shadow (tight, dark) + cast shadow (soft, away from the light). Close-ups need 3 detail scales:
   silhouette, parts, surface marks (screws, seams, print, wear). One flat fill per object = sticker = defect.
7. **Grain on twos.** One global grain layer, re-seeded on a stepped clock (never static: static grain over a moving
   camera reads as dirt; none at all brings back banding after the platform re-encode). Plus one material texture
   per world (paper fibre, halftone, scanlines only on real screens). Values: research/04 §4.6.
8. **Make the world bigger than the frame.** Draw every set at least a third larger than the frame so pull-backs
   and arcs never show an edge (bank-card lesson, research/02 D).
9. **Real things beat drawn things.** Real photos, real UI, real product shapes, real logos when allowed
   (`assets.md`). "All drawn in code" needs a written reason in `PLAN.md` (owner-taste gate 16).

## 4. Depth layers (the plane stack)

Every shot has at least the house minimum of depth layers (house-numbers: Motion, "Depth"). The camera rig
(`camera()` + `plane(cam, d)` in `template/remotion/src/lib/camera.ts`) gives each plane its own parallax.

| Plane | Depth `d` | What lives here | Detail |
|---|---|---|---|
| Sky / back wall | ~0.9 (barely moves) | wall, sky, far horizon | flat, lowest contrast |
| Far set | 0.6–0.75 | shelves, windows, skyline | silhouettes |
| Mid set | 0.3–0.45 | furniture, lamp, machine body | shapes + one highlight |
| Stage | 0 | the surface the hero sits on + the hero | full 3-tone + texture |
| Foreground | −0.2…−0.4 | an out-of-focus edge (cup rim, leaf, cable) | blurred, small share of the frame |

- Neighbouring planes need clearly different depths, or parallax reads as one flat picture sliding.
- The foreground plane exists only in shots where the camera moves; it sells the move.
- Depth values above are the template defaults (research/04 §1.7). Tune per shot, write the reason.

## 5. Composition for 9:16

Zones, sizes and margins are in house-numbers ("Layout"). Read them; do not memorise them.

1. **Design the lower half.** The floor zone is part of the picture (counter, machine, hand), never empty, and
   nothing readable sits where the apps draw their UI (research/02 M6: "empty lower half" was the most common critic
   note).
2. **Hero size.** The hero meets the house hero-size rule on its beat and is fully in frame with the house edge
   margin, measured on the exact beat frame (research/02 M8).
3. **Hero placement.** Upper-middle, on a third line, inside the title zone. Centre only for a deliberate "icon"
   shot. Asymmetric balance: hero + one counterweight.
4. **Hierarchy order:** size > contrast > colour > position. One primary focal point per frame.
5. **Vertical moves read stronger** than horizontal pans in 9:16: a crane travels the tall axis (research/05 §1.1).
6. **The caption band is a no-go zone for heroes.** Art behind it is dimmed by the band mask (`captions.md`).
7. **One idea per frame:** at most one headline or number graphic plus the picture. Labels add a number or name
   the voice does not say; never repeat the caption.
8. **Cards are short and in the world.** Information lives on objects (a screen, a label on a part, a paper note)
   or on a flat panel anchored to an edge, briefly. Long stretches of 2D cards over a dimmed world are a defect.

## 6. Picture first (3D only where it explains)

- **Every frame answers "what idea is this?"** A 12-year-old with the sound off gets the mechanism from the picture.
- **A picture for every idea.** Each sentence of the script has a visible change in the shot table.
- **Simple ideas, rich craft.** Over-correcting to "simple" made GPS v5 "low effort" (one object on plain paper);
  over-correcting to spectacle made GPS v4 a "space tour" (research/02 M4, M5). The bar is both: a clear idea
  AND a crafted world.
- **3D only where depth explains** (a field around a coil, an orbit, an exploded part). Never 3D for "wow". Wrong
  perspective, models snapping between views and decorative lines are rejections, not polish.
- **Show the mechanism, not the noun.** "Coil" is not a coil icon; it is the coil catching the field and the chip
  waking. Action → consequence is visible in every shot.
- **The head fake gets a picture too:** show belief A, then the turn to B (research/01 §2).

## 7. Variety across shorts

Same-looking shorts are an owner rejection ("the same spotlight thingy") and a platform risk (inauthentic content,
research/02 M9). Copy the architecture, never the look.

Keep a **look ledger** in the channel's `CHANNEL.md` (add the table if it is missing): one row per short with look
name, world, base hue, accents, opener shot, signature transition, SFX kit, music track.

A new short must differ from each of the last 3 rows in: **opener shot, world, base hue, signature transition**.
It may share: the motion language, caption system and identity, shading family, grain, the voice.

## 8. Writing PLAN.md

Template: `template/channel/videos/_short/PLAN.md`. Model: the last approved plan of the channel. Write it for the
owner: simple English, short sentences, tables (owner-taste "How to talk").

1. Start from the approved script, real word times (`words.ts` from the real take, never `estimate`) and the
   picked assets.
2. Fill the direction page (§1) and the colour script (§2).
3. List hero objects: what each is, real asset or drawn (with the reason), its colours, its detail level.
4. Shot table on real word times, one row per beat: `# | time | VO | picture | camera | transition in |
   on-screen text | SFX`. Every row has a visible change; every big transition sits on a spoken word; every
   on-screen text cell names the word that unlocks it (no spoilers).
5. Camera plan: the house number of camera beats, the house minimum of move types (`motion-craft.md` §6).
6. Caption system per section (`captions.md`), sound plan (`sound.md`), build order, QA bar.
7. Count the big transitions against the house rate. Count re-hooks against the house spacing.
8. "What I need from you": 1–4 questions, each answerable in one word, with "my pick".

## 9. Style frames (stage 9)

Style frames are the cheapest place to catch a generic look (research/02 D, step 8). Render them before any
full build.

**What to render (the house count, usually these):**
1. Frame 0 (hook): bright, already moving, the consequence on screen, hook caption (system C) on.
2. The mechanism shot: the one picture of the short, at its hold.
3. The middle of the signature transition (the frame where A becomes B).
4. The alternate world (a second colour-script row), with its own caption system if it uses one.
5. The reveal/payoff frame.
6. The last frame (must match frame 0).

**How to render:**
- Real word times, real captions (the real page text at that frame), real assets, final palette, grain on.
- At full frame size, from the real composition code (a `StyleFrames` comp in the short's folder), not a mockup.
- Also make a phone version of the sheet: the same frames at 360 px wide (`review.md` §4).

**How to present to the owner:**
1. One sheet `review/style-frames.jpg`: frames side by side, each labelled `# · time · the VO words`.
2. Under it, the colour script strip (one swatch row per act with its meaning words).
3. Run ONE critic pass first (`review.md` §3, agent `shorts-critic`), fix A and B items, keep the pre-critic
   frames (`review/style-frames-precritic.jpg`).
4. Message: what is new vs the last short (one line), what the critic changed (one line each), what was NOT
   checked, then the question: "OK, build it?" plus at most one choice with "my pick".
5. Log the answer in `NOTES.md` with the exact words.

## Traps
- Starting from the last short's code and changing colours: the look stays the same. Start from §1.
- An accent added "because the frame looks empty". Fix the composition, not the palette.
- A gradient or blur pool "just for atmosphere": it is the banned look. Use stepped flat pools.
- Hero inside the caption band, or crossing the right rail on its beat.
- Drawing a placeholder where a real thing exists (a fake logo, a generic phone when the real UI is allowed).
- A plan with estimated times: the shot table moves when the real take arrives; re-time before "Plan OK".
- Style frames that are not from the composition (a separate mockup): the build then drifts from what was approved.
- Restyling the owner's footage (grade, desaturate) for "consistency": never (owner-taste).
- A critic idea that changes the concept, applied without the owner: show both versions instead.

## Verify before you move on
- [ ] Direction page complete: look name, reference mood, one picture, 3 mood words, world, loop, differs-from.
- [ ] Colour script table with ≤ 3 accents, one meaning each; world changes = transitions.
- [ ] One key light written; pools stepped; grain on a stepped clock; no banned effects.
- [ ] Every shot has the house minimum of depth layers; foreground only on moving shots.
- [ ] Lower half designed on every shot; hero size and edge margin measured on the beat frame.
- [ ] Every frame answers "what idea is this?"; 3D only where it explains.
- [ ] Opener, world, base hue and signature transition differ from the last 3 ledger rows.
- [ ] PLAN.md shot table on real word times; every row has a visible change; on-screen text tied to its word.
- [ ] Style-frame sheet + phone sheet + one critic pass; pre-critic frames kept; owner OK logged.
