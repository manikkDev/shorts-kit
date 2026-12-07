# Review: stills self-check, the 12-item craft grade, scripted checks, the critic pass

Stages 9 (style frames), 10 (build self-check), 11 (v1 review) and 12 (frame scan before delivery) of
`workflow.md`. Pass marks, critic count and stage rules are in house-numbers ("Review"). Sound QA is in
`sound.md` (`mix_qa.py`); this file is about the picture. Agent: `shorts-critic` (`claude/agents/shorts-critic.md`).

Why this file exists: endless critic loops cost the most time (research/02 Q2: 15 rounds on one zone, 12 runs on
GPS v6 that never passed and still got "Approve as is"). A clean critic score is not the owner's taste
(research/02 M2). So: review cheaply and often yourself, run ONE critic pass per stage, fix what matters,
show the owner.

---

## 1. When each review happens

| When | What you look at | Who | Output |
|---|---|---|---|
| While building each shot group | stills at in / hold / out of every beat | you | fixes, no file |
| Stage 9 style frames | style-frame sheet + phone version | you, then ONE `shorts-critic` pass | `review/critic-style.md`, fixed frames |
| Stage 11 v1 | draft render → contact sheet, phone sheet, fast strips, metrics | scripted checks, then ONE `shorts-critic` pass | `review/v1/`, `review/critic-v1.md` |
| Stage 12 before delivery | the final MP4 | scripted checks (§5) | a pass line in `NOTES.md` |

## 2. Self-check at stills (in / hold / out)

Render with the stills tool (`build-render.md`; one browser for many frames). For every beat in the shot table:
- **in** = the first frame after the cut or the beat's word onset,
- **hold** = the middle of the hold after the hero lands,
- **out** = the last frame before the next transition,
- plus the **middle frame of every big transition** and, for the hook, a frame every 0.25 s for the first 3 s.

Tile them in shot order with `# · time · VO words` labels. Ask of every tile:
1. What idea is this? Is it the idea the voice says at this time?
2. Is the hero the biggest, brightest, sharpest thing, fully in frame, outside the caption band?
3. Is the lower half designed? Are the safe zones clean?
4. On the in frame: is anything already moving (no shot starts from rest)?
5. On the hold frame: is the hero still and the world drifting?
6. On the out frame: does the next shot's link (shape, direction, object) already show?
7. Any tell from the anti-slop catalogue (`motion-craft.md` §10)?

Fix before you build the next group. A problem found here costs minutes; found by the owner it costs a version.

## 3. The 12-item per-shot craft grade

Grade each shot 1–10 on the phone-size sheets plus the in/hold/out stills. Anchors: **4** = generic or template,
**7** = clean and correct, **10** = could only belong to this idea and feels hand-animated (research/04 §6).
Pass and rebuild thresholds: house-numbers "Shot grade". An item at the rebuild level means rebuild the shot,
not polish it.

| # | Item | 4 looks like | 7 looks like | 10 looks like |
|---|---|---|---|---|
| 1 | Idea clarity | the picture illustrates a noun | the picture shows the idea the voice says | a mute viewer gets the mechanism from the picture alone |
| 2 | Composition | centred, small hero, dead space | hero big on a third, lower half used, zones clean | clear hierarchy, confident scale, every part of the frame earns its place |
| 3 | Depth | one flat plane, sticker objects | house layer count, shadows present, some parallax | 4–6 planes, aerial perspective, contact + cast shadows, rich parallax |
| 4 | Camera | static or slow zoom | a planned move per beat, eased | motivated move on an arc, already moving after the cut, lands then drifts |
| 5 | Easing and spacing | linear, or one curve everywhere | house curves by role | curves by role, matched joins, durations scale with size and distance |
| 6 | Overlap and secondary | the object moves as one block | shadow and label follow | parts trail by frames, causal stagger, arrivals land and react |
| 7 | Timing to voice | visuals early or late, spoilers | changes on their words, holds long enough | every change on its word (−3…0 f), holds read comfortably |
| 8 | Transition | dissolve, random wipe, or none | motivated, on a word | a match, morph, mask or page linking A and B by shape or motion, with its SFX |
| 9 | Light and colour | glow, random accents, flat fills | one key light, accents follow the colour script | 3-tone shading, stepped pools, value hierarchy, accents = meaning |
| 10 | Texture and finish | banding or static grain, aliasing | grain on, clean edges | grain on twos, a material texture, blur only on fast frames |
| 11 | Type and captions | many styles, jitter, small labels | one system in the fixed band | the channel identity, colour-only active word, no redundant text |
| 12 | Restraint | particles, pulses, pops as decoration | nothing decorative | every moving thing carries meaning; one wow per scene at most |

Write grades as a table per shot group in your notes: shot, 12 numbers, the lowest item, the one fix for it
(curve + duration + property, `motion-craft.md` §0).

## 4. Contact sheet and phone sheet (`tools/review_kit.py`)

From a rendered video, never from code:

```
python "$SHORTS_KIT/tools/review_kit.py" "<short>/export/<slug>-v1.mp4" "<short>/review/v1"
```

Run it with the venv python named in the tool's header. It writes:
| File | What it is | Read it for |
|---|---|---|
| `contact.jpg` | every 0.5 s, 6 across, time labels | flow, variety, one idea per frame, colour script |
| `phone.jpg` | 1 fps at 360 px wide | readability, captions (`captions.md` §8), hero size at phone size |
| `strip_fast1.jpg`, `strip_fast2.jpg` | 12 consecutive frames at the 2 fastest moments | strobing, blur where needed, broken in-betweens |
| `metrics.json` | longest static run, near-blank frames, max gap between visual events, fast moments | the scripted checks in §5 |

For the hook, add the dense stills sheet (every 0.25 s, first 3 s) from §2. For stage 9, make the phone sheet
from the style frames (same frames at 360 px wide).

## 5. Scripted checks (cheap, run before the critic and before delivery)

1. **Code lint** (in the short's source folder; inspect every hit, multi-line calls can hide):
   ```
   grep -rn "interpolate(" . | grep -v "easing" | grep -v "linear-ok"
   grep -rn "spring(" . | grep -v "springPreset"
   grep -rn "Easing.bezier(" . | grep -v "motion-kit"
   grep -rnE "Math\.random|Date\.now|new Date\(|performance\.now" .
   ```
   Every hit is fixed or carries a written `// linear-ok: <reason>`.
2. **Caption pages:** every page within the house word and character limits; no page ends on a function word
   (list in `captions.md` §3); no page shorter than the house page time.
3. **No-spoiler frames:** for every item in the PLAN's "on-screen text" column (titles, numbers, labels), take
   the start time of the word that unlocks it from `words.ts`, render the frame 3 f before (`round(start × 60) − 3`)
   and 6 f after. The item must be absent before and present after. Also check that no frame announces the next
   part.
4. **Safe zones:** draw the house Layout zones (top safe, caption band, floor limit, right rail, edge margin) over
   each beat's hold still and the hook frames. Nothing readable in a no-text zone; the active element inside
   the edge margin; the hero meets the house hero size.
5. **Black and blank frames:** `metrics.json` `near_blank_frames` must be 0. Also:
   ```
   ffmpeg -i "<file>.mp4" -vf "blackdetect=d=0:pix_th=0.05" -an -f null - 2>&1 | grep black_start
   ```
   must print nothing. Look at frame 0 and the first frame of every render chunk (async loads fail there).
6. **Static and pacing:** `longest_static_run_s` under the house "nothing frozen" limit;
   `max_gap_between_visual_events_s` near the house picture-change cadence (a long gap: look at those seconds).
7. **Last frame = frame 0 (loop):**
   ```
   ffmpeg -i "<file>.mp4" -vf "select=eq(n\,0)" -frames:v 1 review/first.png
   ffmpeg -sseof -0.1 -i "<file>.mp4" -update 1 review/last.png
   ffmpeg -i review/first.png -i review/last.png -lavfi ssim -f null -
   ```
   Look at both side by side and at a strip across the seam (last 6 frames + first 6 frames). The loop must be
   invisible: same framing, hero in the same place, motion continuing in the same direction. Log the SSIM line.

Record results in `NOTES.md` as one line per check: pass, or what failed and the fix. Example:
```
2026-12-08 v1 checks: lint pass · pages pass · spoilers: "13,560,000" title 2 f early → moved to word −2 f ·
safe zones pass · blank 0 · static 0.9 s · loop seam invisible (SSIM 0.97)
```

## 6. The critic pass (one per stage, on Opus)

**Count:** one `shorts-critic` pass at stage 9 (style frames) and one at stage 11 (v1). No second pass on the same
stage; no numeric loop (house "Critic").

**Before you call it:** the scripted checks are done, so the critic spends its attention on taste and craft.

**What to give it** (paths, not pasted content): the sheet(s) (`style-frames.jpg` + phone version, or the `review/v1/`
folder), `PLAN.md`, `NOTES.md` (it lists what the owner already approved), the channel's `CHANNEL.md`, and the
stage. It reads `owner-taste.md`, this file and `motion-craft.md` §10 itself.

**What comes back:** a verdict line, then items A/B/C, each with time or tile, what is wrong, why it matters, the
fix as a spec, and the rule it breaks; then "keep" (what works) and "not checked".
| Priority | Meaning | What you do |
|---|---|---|
| A | hurts understanding or retention, or breaks a gate (spoiler, safe zone, banned look, idea unclear) | fix now |
| B | looks generic or amateur (an anti-slop tell, a 4-level checklist item) | fix now |
| C | polish | fix only if cheap and safe; else list it for the owner |

A useful item versus a useless one:
| Useless | Useful |
|---|---|
| "The coil shot feels flat, make it more dynamic." | B3 · shot 3, 9.2 s · coil and card on one plane, no parallax while the camera arcs · reads as a scaled picture · split into stage (card, d 0) and mid (machine, d 0.4), add a foreground cup rim (d −0.3) during the arc · review §3 #3 |
| "Captions could be better." | A2 · 21.4 s · page "the power is" ends on a function word and flashes for 0.3 s · hard to read · rewrite as "A few centimetres away" / "the power is gone" · captions §3 |

**Rules:**
1. **The owner's taste beats the critic.** If an item contradicts `owner-taste.md` or an owner decision in
   `NOTES.md`, drop it and say so in your report.
2. **Never rebuild what the owner approved** (script, voice, music, look, style frames after "OK, build it").
   A critic item that would change an approved thing goes to the owner as an option, not into the build.
3. **Keep the pre-critic version** (`review/style-frames-precritic.jpg`, `export/<slug>-v1-precritic.mp4` or the
   commit) whenever a fix changes the concept; the owner preferred the simpler pre-critic version before
   (research/02 Q2).
4. **Fix once.** Apply A and B, re-check only the changed shots with stills (§2), then go to the owner.
5. Save the critic's output as `review/critic-<stage>.md`; log in `NOTES.md` what was fixed and what was dropped.

## 7. Reporting to the owner

Short, honest, in simple English (owner-taste "How to talk"):
1. What is attached (sheet or file; light proxy if the file is too big to preview).
2. What the critic changed (one line each) and what you dropped and why.
3. What was NOT checked (for example "I measured the mix, I can't hear it").
4. One question answerable in one word ("OK, build it?" / "Approve?"), with "my pick" if there is a choice.
Never call anything "perfect".

## Traps
- Reviewing code instead of frames: the owner sees pixels. Every review starts from a render or stills.
- Grading at full size only: phone size is where small labels, thin lines and weak contrast fail.
- Running a second critic "to confirm": it finds new small things forever. One pass, then the owner.
- Applying a critic idea that restyles the owner's footage or changes the concept without asking.
- Treating a 7 as failure: 7 is clean and correct. Spend effort on items at 4–6.
- Checking spoilers only on captions: titles, labels and numbers are the usual offenders.
- Forgetting chunk seams: a black or empty first frame of a chunk passes a quick watch.
- Calling the loop "fine" without looking at the seam strip.

## Verify before you move on
- [ ] In/hold/out stills checked for every beat of the group; hook frames every 0.25 s.
- [ ] 12-item grade written per shot; nothing at the rebuild level; lowest items fixed with a spec.
- [ ] `review_kit.py` sheets made and read (contact, phone, fast strips, metrics).
- [ ] Lint clean; caption pages clean; no-spoiler frames checked; safe zones drawn and clean.
- [ ] No black or blank frames (metrics + blackdetect); frame 0 and chunk starts looked at.
- [ ] Static run and event gap within house limits; loop seam invisible, SSIM logged.
- [ ] Exactly one critic pass for this stage; A and B fixed; pre-critic version kept; dropped items explained.
- [ ] `NOTES.md` updated: checks, critic summary, the question to the owner.
