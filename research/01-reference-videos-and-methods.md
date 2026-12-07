# 01 — Reference videos and methods: what is worth stealing

Source pack: five creator-education shorts (each promotes a free "skill" for Claude via a
comment-keyword DM funnel), one scripting-method PDF (the "SCRIPT method"), plus two companion
packs already read elsewhere (desire hooks, sound-effects guide). All analysed 2026-12-07.
Creators are deliberately not named. Quotes are kept to short phrases; everything else is paraphrase.

How it was watched: faster-whisper large-v3-turbo transcripts (word timestamps), contact sheets at
1 frame / 1.5 s, and for Video-38751 dense strips at 10–20 fps around every move, plus scene-cut
detection (ffmpeg `scene>0.25`) and speech-rate counts.

## 0. Map: which video is which

| File | Length / format | What it promotes | Companion pack | Verdict for us |
|---|---|---|---|---|
| Video-38751 | 31 s, 1:1, dark + coral | "motion physics & easing" skill for AI motion | none (skill not available) | **USE (core)** |
| Video-74390 | 108 s, 9:16, neon lime 3D | 4-step story loop (stakes, big question, head fake, re-hook) | desire-hooks skill | **USE structure, ADAPT framing** |
| Video-21040 | 42 s, 9:16, pastel 3D + coral UI | SCRIPT method (6 steps, 10 hooks, fact check) | the SCRIPT-method PDF | **ADAPT** |
| Video-56681 | 57 s, 9:16, black + yellow, mascot | 3 free SFX tools (Earshot, SFXWright, Openverse API) | sound-effects guide | **USE (tools + one filter rule)** |
| Video-38223 | 36 s, 9:16, talking head + gold UI | one-shot "animated explainer" skill; Fish Audio voice | none | **ADAPT 3 ideas, SKIP the rest** |

### Measurements across all five (the house style of top AI-motion creators)

| Video | Hard cuts detected | New visual idea every | Speech rate | Captions |
|---|---|---|---|---|
| 38751 | 1 | ~2.0 s (15 beats / 31 s) | 2.8 words/s | kinetic line top-third, 1 accent word |
| 21040 | 5 | ~1.5 s | 3.0 w/s | white label boxes with selection handles |
| 38223 | 3 | ~1.5 s | 4.3 w/s | one uppercase word at a time, mid-frame |
| 56681 | 2 | ~1.5 s | 3.9 w/s | 2-line headline top + word pill bottom |
| 74390 | 0 | ~1.5–2 s | 3.8 w/s | 3-word chunks, active word in accent pill |

Takeaways that hold for all five:
- **Almost no hard cuts.** Scenes change every 1.5–2 s, but via zoom-through, morph, rack focus,
  whip with blur, or a camera move. Scene detection finds 0–5 cuts per video. Continuity is the look.
- **One dark ground + one accent hue.** Accent goes on one word per line and on the one object
  that matters. Everything else is neutral greys.
- **Two text layers with different jobs:** a top "headline" (what this part is about, 2 lines,
  white + accent) and a bottom/inline caption (what the voice is saying now). They never compete.
- **A persistent object carries the viewer** (a glowing ball, a racetrack map, a mascot, a document
  card) and returns at the end, so the last frame rhymes with the first (built-in loop).
- **Honesty labels** on demo footage ("Example output", "Illustrative") in small grey type. Cheap trust.
- Their speech rate (3.8–4.3 w/s) is faster than ours (≈2.3 w/s). That is a talking-head/sales
  pace. Do not copy it; our calm-explainer pace is right, but our *visual* cadence should match theirs.

---

## 1. Video-38751 — keyframe and animation craft (in depth)

### 1.1 What it says vs what it shows
The voice says only this: AI motion looks robotic because of *how the motion is described*, not
the AI; the creator wrote a long reference file on motion principles, easing curves and techniques,
paired it with pro animation references, and fed it to Claude as a skill. The real method is in
the visuals, which demonstrate each principle while the voice talks. Reconstructed from frames:

| Time | What is on screen | Principle demonstrated |
|---|---|---|
| 0.0–3.9 | a white diamond sliding left/right labelled `ease: linear`; a speed graph that is a flat line with equal ticks | linear = constant speed = robotic. The "bad" example is shown first. |
| 2.0–2.5 | the word "robot" typed in monospace with a block cursor | typography mirrors meaning (style swap per word) |
| 4.0–5.3 | panel defocuses away; an orange ball falls, stretched tall while falling, accelerates (ease-in), hits a floor line | gravity = ease-in; stretch on fast travel |
| 5.3–5.8 | ball squashes on impact; 2–3 elliptical ripple rings expand and fade | "land, then react": the in-curve ends in a reaction (secondary motion) |
| 5.8–6.1 | ball morphs (scale up + corner radius) into a rounded-square app card with a sparkle icon | match-morph transition, no cut |
| 6.0–6.6 | "The problem isn't AI" — words arrive out of order, each blurred, offset and tinted accent, then settle to white | stagger + blur-in + colour settle; nothing in sync |
| 6.9 | the card has a slight resting tilt | idle motion: nothing ever fully freezes |
| 8.0–9.7 | prompt bar: user types "animate it smoothly", deletes it, types "animate it outExpo, 0.6s" | **the thesis: name the curve and the duration, never adjectives** |
| 9.75–10.3 | the orange send button scales up exponentially until it fills the frame (whole frame turns coral, heavy blur), then the next scene resolves out of it | zoom-through transition ≈ 0.5 s total |
| 10.3–11.5 | file title types in word by word (~100 ms apart) with fade + blur | stagger rhythm |
| 12–15.5 | the file scrolls: 7 numbered laws (checked off one by one), 4 curve cards (outExpo, inOutCubic, inCirc, outQuart, each with a dot riding the curve), 3 technique cards (stagger, overlap, motion blur) | the actual curriculum (see 1.2) |
| 16.0–16.9 | the whole document as a 3D card, tilted in perspective, slowly drifting; then whips left with strong directional blur | the camera never parks; fast motion smears |
| 17.0–18.1 | "2 years … 5 years": digits roll with vertical motion blur (~0.2 s per step), a dot travels a 5-stop timeline | counter with blur; progress metaphor |
| 18.2–18.4 | "5 years" rack-defocuses out while "a motion designer" focuses in; **timeline dots become keyframe diamonds** | rack focus + object continuity across scenes |
| 18.4–19.2 | three keyframe lanes (position, scale, opacity) with a sweeping playhead; keys deliberately offset: position 3 keys, scale 5, opacity 3, almost none on the same frame | per-property timing, offsets, few keys |
| 19.5–21.5 | file icon + "+" + three reference cards fanned in a slight arc | grouped stagger, depth |
| 22.0 | coral flash fills frame (zoom-through again) into a "Claude learning SKILL.md 83%" state | progress beat |
| 24–25 | toggle switch flips with a quick whip | micro-interaction, ~150 ms |
| 25.5–27.0 | "$49" struck through, then "FREE" slams in huge (scale-down from big + blur, small square debris), settles to accent | impact/slam with debris |
| 27.5–31 | typed comment, sent; doc icon floats in; big accent keyword + italic serif sub-line | end card |

Look and feel: warm charcoal ground with a soft radial glow and vignette; frosted cards with 1 px
light borders and big radius; one coral accent; sans bold for statements, italic serif for asides
("But here's the thing."), monospace for code/robotic words. Depth of field is used constantly:
whatever is entering or leaving is blurred.

### 1.2 The seven laws (paraphrased from the file shown on screen)
1. Easing *is* the emotion. The curve decides how a move feels; pick it on purpose.
2. Overlap, don't chain. The next thing starts before the last thing finishes.
3. Things that accelerate in must land and react (squash, ripple, settle, a sound).
4. No dead frames. Something is always moving, even if only 1–2 %.
5. The camera never parks. There is always a slow drift, push or parallax.
6. Nothing moves in sync. Offset starts, durations and properties.
7. Fast motion smears. Add motion blur (or stretch) when something moves fast.
Curves named on screen: outExpo (shown as 1 − 2^(−10t)), inOutCubic, inCirc, outQuart.
Techniques named: stagger, overlap, motion blur. The skill tagline lists motion, easing, camera, blur.

### 1.3 Reconstructed method we enforce in Remotion
Everything below has a number so a reviewer (human or agent) can check it.

**A. Curve vocabulary (only these; `Easing.bezier`).** Ban bare `interpolate` without `easing`.

| Token | Bezier | Use for |
|---|---|---|
| `OUT_EXPO` | (0.16, 1, 0.3, 1) | default entrance: text, cards, callouts arriving and braking hard |
| `OUT_QUART` | (0.25, 1, 0.5, 1) | softer entrance, large objects, camera arrivals |
| `IN_OUT_CUBIC` | (0.65, 0, 0.35, 1) | A→B moves of something already on screen; camera pushes (= existing `IOE`) |
| `IN_OUT_QUART` | (0.76, 0, 0.24, 1) | dramatic reposition, scene-scale moves |
| `IN_CUBIC` / `IN_CIRC` | (0.32, 0, 0.67, 0) / (0.55, 0, 1, 0.45) | exits, falls, things accelerating into an impact or off frame |
| `IN_EXPO` | (0.7, 0, 0.84, 0) | the first half of a zoom-through (object rushes up to fill the frame) |
| `OUT_BACK` | (0.34, 1.56, 0.64, 1) | pops of small UI (icons, badges, ticks) only (= existing `POP`) |
| `spring` | damping 14–20, mass 0.6–1, stiffness 120–200 | physical settle after impact; one bounce max |
| linear | — | allowed only for constant phenomena: clock hands, rotation, progress, scrolling tickers, waves |

Rule: entrance = OUT family, exit = IN family, on-screen move = IN_OUT family. Exits run at
0.6–0.75× the entrance duration.

**B. Durations (at 30 fps; double frames at 60).**

| Action | ms | frames @30 |
|---|---|---|
| micro UI (toggle, tick, cursor, button press) | 120–200 | 4–6 |
| single word / label in | 300–450 | 9–14 |
| card / panel / diagram element in | 450–650 | 14–20 |
| object travel across ≥ half the frame | 600–900 | 18–27 |
| exit | 200–350 | 6–10 |
| transition between ideas (zoom-through, rack focus, morph) | 350–600 | 10–18 |
| counter roll per step | 150–250 | 5–8 |
| hold after a reveal before the next move | ≥ 500 (≥ 1000 for anything to read) | ≥ 15 / 30 |
Readable hold for on-screen text: 0.5 s + words ÷ 3.5 s.

**C. Overlap and stagger (law 2 and 6).**
- Words in a line: 50–80 ms apart (2 frames @30). List items / cards: 80–120 ms (3–4 frames).
  Bars in a chart: 30–50 ms. Never more than ~8 items before the stagger total exceeds 0.6 s;
  compress the gap rather than drag.
- The next element starts when the previous is 50–70 % through its curve, not at 100 %.
- Within one element, properties do not share a start/end: position leads; opacity is done by
  40 % of the move; blur clears by 60–70 %; scale settles 2–4 frames after position; colour
  (accent → white settle) finishes last, ~300–500 ms after arrival.
- Check: in any 3-frame window, no more than 2 elements may start a move (except one deliberate
  "everything hits together" beat per video, usually the reveal).

**D. Anticipation, landing, follow-through (law 3).**
- Anticipation for big moves only: 3–6 % opposite drift over 80–150 ms, then go.
- Overshoot: 3–8 % for UI pops (OUT_BACK), 0 % for text lines and large panels (they brake with
  OUT_EXPO instead).
- Every ease-in arrival ends in a reaction within 0–2 frames: squash 10–20 % (organic objects
  only, never text or UI cards), ripple rings (2–3 rings, scale 1→2.5, opacity 0.6→0 over
  400–600 ms, OUT_QUART), a 2–4 px camera nudge, and a sound.
- Follow-through: child parts (labels, glows, shadows) lag the parent by 2–4 frames.

**E. Always-alive frame (law 4 and 5).**
- Camera wrapper on every scene: push 1.00 → 1.04–1.06 scale across the scene, or a 20–40 px
  pan, IN_OUT_CUBIC. Plus optional ±0.5–1° roll drift. Never a static frame for > 1 s.
- Idle on resting objects: ±1–2° rotation or ±3–6 px float on a sine, period 3–5 s, phase-offset
  per object (law 6).
- Background: slow glow/gradient drift or particle field moving at 1–3 % of frame per second.

**F. Motion blur and smear (law 7).**
- If an element moves more than ~25 px per frame (1080 wide), give it directional blur
  ≈ 0.4 × px/frame (cap 40 px) or `@remotion/motion-blur` `CameraMotionBlur` on that layer only.
- Text entering/exiting gets Gaussian blur 8–14 px → 0 (in) or 0 → 10 px (out).
- Fast whips: 200–300 ms with blur; the frame in the middle of the whip is allowed to be illegible.
- Cost: CSS blur on full-frame layers is expensive in render; blur small layers, or use the
  sampled motion-blur only for the 6–10 frames that need it.

**G. Keyframe economy and "graph-editor thinking".**
- Per property per action: 2 keys (simple move), 3 (move + overshoot or hold), 4 max
  (anticipate, go, overshoot, settle). If you need more, it is two actions.
- Think in the speed graph, not the value graph: the fastest point of an entrance is at the
  start (OUT), of an exit at the end (IN), of a move in the middle (IN_OUT). A flat speed graph
  (linear) is the robotic look shown at 0–4 s of the video.
- Separate X and Y when an object travels: X on IN_OUT_CUBIC, Y on OUT_QUART (or vice versa)
  gives a natural arc for free. Straight diagonal lines read as mechanical.
- Motion paths: arcs for anything thrown or flying; straight lines only for UI that slides on rails.

**H. Transitions (because hard cuts are almost absent in pro work).** Pick per idea change:
1. *Zoom-through:* an on-screen object (button, dot, planet) scales up IN_EXPO 200–300 ms until
   it fills the frame, then the next scene emerges OUT_EXPO 300 ms with blur clearing.
2. *Rack focus:* outgoing layer blurs 0→16 px and dims, incoming sharpens 16→0, 300–400 ms,
   overlapping by ~50 %.
3. *Match morph:* an object becomes the next scene's object (dots → keyframes, ball → card,
   satellite → GPS dot). Strongest option; plan it in the storyboard.
4. *Whip:* 200–300 ms directional slide + blur, both scenes moving the same direction.
A hard cut is allowed on a beat drop / punchline only, ≤ 3 per video.

**I. Typography motion.**
- Line enters word by word: opacity 0→1, y +16–24 px → 0, blur 10 px → 0, OUT_EXPO 350 ms,
  50–80 ms stagger. Non-accent words arrive tinted accent and settle to white over 400 ms;
  the one accent word stays accent.
- Style swap carries meaning: monospace for code/machine words, italic serif for asides and
  turns ("But here's the thing" moment), bold sans for claims.
- Number reveals roll digit by digit with vertical blur, then hold ≥ 0.8 s.

**J. Prompting rule (the thesis of the video).** In every motion brief, plan and code comment,
replace adjectives with spec: never "smoothly / snappy / dynamic"; always
`OUT_EXPO, 0.6 s, y +24 → 0, blur 10 → 0, stagger 60 ms`.

### 1.4 Enforcement hooks for the kit
- `motion.ts`: export only the tokens in A–B (curves, durations, stagger) + `enterWord`,
  `exitFast`, `cameraDrift`, `idle`, `impact` helpers. Scenes import tokens; no raw numbers.
- Lint (cheap grep in the QA step): fail on `interpolate(` without `easing:` unless the line has
  `// linear-ok: <reason>`; fail on raw `Easing.bezier(` outside `motion.ts`; warn on any
  scene component without `cameraDrift`.
- Frame QA: render the speed check: sample an element's position every frame for one move and
  confirm the peak speed is where the token says (start for OUT, middle for IN_OUT).
- Review question list: Where is the camera moving? What lands and how does it react? Which
  things start on the same frame and why? Where is the blur? Is any frame static > 1 s?

Verdict: **USE.** This is the single most valuable item in the pack. It matches our premium
motion bar and turns it into checkable numbers.

---

## 2. Video-74390 — the story loop (companion to the desire-hooks pack)

What it teaches: a four-step loop for holding attention, sold with a casino analogy.
1. **Stakes** = someone to root for + something at risk + urgency; only needs to be personally
   relevant, not life-or-death.
2. **Big question** = give just enough context that a question forms in the viewer's head.
   Stakes buy attention; the question buys curiosity.
3. **Head fake** = set up expectation A, then turn to B. Contrast is what makes it unskippable.
4. **Re-hook** = open the next loop immediately after closing one. Good stories have one loop,
   great ones cascade loops.

On-screen craft worth copying:
- One recurring map object (an infinity racetrack with 4 numbered stations) returns at each step
  as the chapter marker, then reappears complete at the end as the recap. A map makes a 60-s
  explainer feel structured.
- The A/B head fake is shown literally: two cards, a road heading to A, then it bends to B.
- A glowing ball travels between scenes as the "viewer's attention" (continuity object).
- Last frame returns to the first frame's phone card: visual loop.
- Captions: 3-word chunks, active word in a lime pill; section title top in 2 lines (white label,
  accent title).

Verdict: **USE the structure, ADAPT the framing.** Our rules already have stakes and the big
question; the **head fake is the missing piece** and is perfect for science explainers: the
common belief is A, the real mechanism is B. Drop the casino/addiction pitch (manipulative tone,
off-brand). The cascading-loop idea is our "re-hook every 6–10 s" rule, stated better.

## 3. Video-21040 + the SCRIPT-method PDF

What the video teaches: generic one-line prompts give generic hooks and invented facts; a six-step
method with copy-paste prompts gives ten hooks, a script with an edit plan, and a sourced fact check.
Craft: pastel 3D landscapes behind glass UI; captions as white label boxes with design-tool
selection handles; redaction blocks for "made up"; a brace-framed end card. Fine, but its pastel
look is off-brand for us.

### 3.1 The method (PDF), condensed
- **S – Set the brief:** niche, audience, platform, length (+ word count), goal, tone, one topic,
  must-include facts, CTA. Saved once per series.
- **C – Craft hooks:** ask for 10 hooks, each < 12 words, each a different style, no clickbait the
  video cannot pay off; rank top 3 with a one-line reason. Six styles: contrast, shock number,
  mistake, secret, promise, open loop. Hook also goes on screen as big text (sound-off viewers).
- **R – Run the structure (short form):** Hook 2–3 s · Setup ~15 % · Tension ~30 % ·
  Payoff ~40 % · CTA last 3–5 s. Output as a 3-column table *Time | Voiceover | On-screen*,
  which doubles as the edit plan.
- **I – Inject retention:** a pattern interrupt every 5–8 s (question, twist, number reveal,
  visual change, sound hit, re-hook). A "bored viewer" pass marks every scroll-away point and fixes it.
- **P – Polish & proof:** sound spoken; within 10 % of target words; no sentence longer than one
  breath; every number checked; present-tense claims still true; CTA is one line.
- **T – Test & track:** first-3-s views → hook; average watch time → middle; drop-off point →
  cut there; shares/saves → payoff value; comments → CTA. Keep a hook swipe file; after N videos
  ask Claude to extract 3 new brief rules from the stats.
- **Bonus, 3-pass fact check:** (1) extract every claim into a table: claim, type (name, date,
  number, quote, ranking, "first ever"), confidence, can it change over time; include hook and
  on-screen text; (2) verify each with web search: best primary source, date, link, verdict
  CONFIRMED / NEEDS REWORDING / WRONG / CAN'T VERIFY, plus a safer rewrite; (3) skeptic pass:
  play the most annoying "well, actually" commenter and make every line defensible but punchy.
- **Red flags:** superlatives ("biggest", "first ever", "only"), live numbers (prices,
  valuations), people's current roles, famous quotes, round percentages. Hook claims need two
  sources you open yourself; prefer primary sources; check the date; save sources for replies.
- Word-rate table: 60 s ≈ 135–150 words at 2.3–2.5 w/s.

### 3.2 Fusion with our script rules
Our rules: stakes in line 1 · one big question open by 3 s, answered at 70–85 % · re-hook every
6–10 s · payoff + loop · 120–133 words for ~55 s · sentences ≤ 12 words.

| Beat | Time (55 s) | Words | Source |
|---|---|---|---|
| Hook: stakes + big question | 0–3 s | 6–12 | ours (stakes line 1) + their hook test |
| Setup: the everyday thing, the common belief (A) | 3–10 s | 15–20 | their Setup 15 % + loop step 2 |
| Tension: head fake, "it's not A", 2–3 clues, each a re-hook | 10–38 s | 60–65 | their Tension + Interrupts, loop step 3–4 |
| Reveal: the answer to the big question (B) | 38–47 s (70–85 %) | 20–25 | ours (keep late) |
| Payoff + loop line back to line 1 | 47–55 s | 12–18 | ours; replaces their CTA |

Conflicts and how we resolve them:
- Their Payoff starts at ~55 %; ours holds the answer to 70–85 %. **Keep ours**: for curiosity
  explainers the late answer is the retention engine. Their "payoff" maps to our reveal + loop.
- Their interrupt cadence 5–8 s vs ours 6–10 s: **verbal** re-hook every 6–10 s (ours);
  **visual** change every 1.5–3 s (measured in all five videos). Two clocks, both enforced.
- Their CTA ("follow / comment a keyword") vs ours: no keyword CTA. End on the loop line; at
  most a 3-word follow nudge in the caption, never in the VO.
- Word count: their 135–150 / 60 s and our 120–133 / 55 s are the same rate (≈2.3 w/s). Keep ours.
- "Hook on screen as text": yes, in sync with the voice (never ahead of it — spoiler rule).

Adopt as-is: 10 hooks in ≥ 5 styles → rank top 3; the 3-column script table (ours gets a 4th
column, *SFX*); the bored-viewer pass; the read-aloud polish checklist; the 3-pass fact check and
red-flag table; the swipe file + monthly stats-to-rules prompt (feed Buffer/YouTube analytics).

Verdict: **ADAPT.** The fact check and table format are immediately useful; the structure needs
our late-reveal timing.

## 4. Video-56681 — sound effects (companion to the SFX guide)

What it teaches: Claude's motion is good but its SFX are bad; three free tools fix that.
Earshot = a library of ~900 SFX written as code that "listens" for the agent and can synthesise
missing ones; SFXWright = turns a shot list into a sound list, places each sound on its sync point,
then verifies each lands on the picture (reported lag in ms); Openverse API = 5 M+ openly licensed
audio files. The useful catch: of those, ~4 M are Wikimedia recordings and ~640 k are music
(Jamendo); the SFX are the ~590 k from Freesound. So filter Openverse to **source=freesound,
license=cc0** (no attribution needed).

Craft: black + yellow, a small pixel mascot that reacts in every scene (continuity object),
2-line top headline (white + yellow), word pill caption at the bottom with the keyword highlighted,
real numbers rolled up as counters with a source line ("Openverse API, 30 Nov 2026"),
"Example output" labels on demo panels, tilted 3D UI cards on a dark grid floor.

Verdict: **USE.** The Freesound-CC0 filter and the "sync-point list + verify it lands" step slot
directly into our sfx_stem pipeline. Also steal: cite the source and date on any stat card.

## 5. Video-38223 — one-shot animated explainer skill (no file supplied)

What it claims: viral animated explainers can be made from one concept in ~20 min; one skill
writes the script, builds animations and captions and does the voiceover; Fish Audio's expressive
model is directed with plain-English tags (shown as a bracketed tag like "quiet wonder, slow build").
Craft: talking head in the lower half, UI upper half; one-uppercase-word captions; gold accent;
view counts rolling (2.7M → 24.9M → 27.2M) as social proof; a sample explainer about a habit app.

Verdict: **ADAPT three ideas, SKIP the rest.**
- Voice direction as a written line per beat ("quiet wonder", "dry aside", "urgent, low") —
  apply via ElevenLabs v3 audio tags / style settings, still gated by `voice_qa.py`.
- Rolling number counters for any big number in the script.
- A 1-word "punch caption" only on the 3–5 key words of the video, not as the caption system.
- Skip: talking head (we are faceless), one-shot "concept in, video out" (it is how slop is made;
  our plan → approve → build gates stay), the social-proof view counter.

## 6. Desire hooks — honest assessment

The pack offers five outcome-first templates: **Proof** (a result I/they got), **Case** (a named
example who got a result), **Path** (how to get from where you are to the result), **Restart**
(what I'd do if I started over), **Turnaround** (from bad to good). They are built to sell a
transformation, and our channel sells nothing and explains how things work. Viewers of an
explainer do not want an outcome; they want the *click* of understanding. So:

| Template | Transfers? | How |
|---|---|---|
| Proof | No | We have no results to prove. Faking one is clickbait. |
| Case | Partly | Only as a real historical/scientific case ("In 1999, a probe was lost because…"), which is just an open-loop story hook. |
| Path | **Yes, reframed** | The path of a signal, particle or idea: "From X to your pocket in 3 steps". Curiosity about the journey, not the outcome. |
| Restart | No | First-person and advice-shaped; off-format for a faceless explainer. |
| Turnaround | **Yes, reframed** | Before/after of a *problem* or *belief*: "it used to be impossible / you think it works like A; then / actually B". This is the head fake in hook form. |

What does transfer from the pack generally: lead with the most concrete, specific thing; keep
the hook < 12 words; make the viewer the subject ("your card", "your phone").

**Worked example 1 — Turnaround as curiosity (noise-cancelling headphones)**
- L1 (stakes + question): "Your headphones make silence by playing *more* sound. How?"
- Head fake (A): "You'd think they just block the noise, like earplugs."
- Turn (B): "They don't. Tiny mics hear the roar first."
- Re-hooks: "Then the chip does something odd." · "It flips the wave upside down."
- Reveal at ~75 %: "Peak meets trough. The two waves cancel. Your ear hears almost nothing."
- Loop: "So the quietest thing in the plane… is a speaker." (back to line 1)
- Fact-check flags: low rumble cancels well, voices and sudden sounds less so — say "almost".

**Worked example 2 — Path as curiosity (QR codes)**
- L1: "Those three squares on every QR code? A car factory put them there."
- Big question by 3 s: "Why three, and why squares?"
- Path: factory floor 1994 (tracking car parts fast) → the scanner's problem (which way is up?)
  → the fix (three corner markers give position and rotation) → your restaurant menu.
- Head fake: "It's not decoration, and it's not the data."
- Reveal at ~80 %: "The squares tell the camera where the code is and which way it's turned —
  from any angle, in a fraction of a second." (avoid an exact speed unless sourced)
- Loop: "Next time you scan a menu, look for the corners. That's the factory."
- Fact-check flags: origin company and year need two sources; "every QR code" is true for
  standard QR (Micro QR has one marker) — say "most" or name standard QR.

Verdict: **ADAPT two templates (Path, Turnaround) as curiosity hooks; SKIP Proof, Restart, and
Case except as a true story.** The real win from this pack is the companion video's head fake.

---

## 7. Steal list — the 10 most valuable rules

1. **Spec, never adjectives:** every motion is written as curve + duration + property ranges
   (`OUT_EXPO 0.6 s, y +24→0, blur 10→0`). Linear only for constant phenomena.
2. **Fixed curve vocabulary** (OUT_EXPO / OUT_QUART / IN_OUT_CUBIC / IN_CUBIC / OUT_BACK, one-bounce
   spring); entrances OUT, exits IN at 0.6–0.75× duration, moves IN_OUT. Lint for raw `interpolate`.
3. **Overlap and offset:** next element starts at 50–70 % of the previous; 50–80 ms word stagger,
   80–120 ms item stagger; properties inside one element never share start and end frames.
4. **Land, then react:** every ease-in arrival gets squash/ripple/nudge + a sound within 2 frames.
5. **The camera never parks, no dead frames:** scene drift 1.00→1.05 and idle ±1–2° / ±3–6 px on a
   3–5 s sine; nothing static > 1 s.
6. **Fast motion smears, entering things are out of focus:** blur ≈ 0.4 × px/frame when moving
   > 25 px/frame; text blur 10→0 on entry.
7. **Transitions, not cuts:** zoom-through, rack focus, match morph, whip; ≤ 3 hard cuts per video,
   and plan at least one match morph per short in the storyboard.
8. **Two clocks:** a visual change every 1.5–3 s, a verbal re-hook every 6–10 s; the answer lands
   at 70–85 %, the last frame rhymes with the first.
9. **Head fake as the spine:** state the common belief (A), break it, then build the real
   mechanism (B). Hooks: 10 options in ≥ 5 styles, < 12 words, rank top 3.
10. **3-pass fact check before voice:** claim table → primary sources with dates and verdicts →
    skeptic rewrite; hook claims need two sources; stat cards show source + date; Freesound-CC0
    only for library SFX, every sound on a verified sync point.
