# Captions: the four systems, page writing, safe zones, a channel's own caption identity

Used at stage 8 (plan: caption system per section), 9 (style frames carry real captions) and 10–11 (build,
phone-sheet check). Sizes, band, width, page limits and timing are in house-numbers ("Captions", "Layout");
this file links to them. Template component: `template/remotion/src/lib/Captions.tsx`, prop
`system: 'A' | 'B' | 'C' | 'D'` (read the component header for the other props).

Why this file exists: captions failed three ways (research/02 C1–C3). First they jittered and sat off-centre;
then the "fixed" system (Inter 800 + outline + one highlight) was correct but looked like every AI short
("captions are also so ass"). Outline-and-highlight is now the platform default look, so the style alone is not
distinctive; restraint, typographic finish and a channel identity are (research/04 §3).

Domain skill: kinetic-typography (mask/clip reveals for titles; skip its CSS-keyframe harness: CSS animations
are not frame-driven in Remotion). `remotion-captions`: only its transcription/SRT notes.

---

## 1. Rules common to every system

1. **One caption track** from the first word to the last, in **one fixed band** (house "Caption band"). It never
   moves, never changes system mid-sentence, never blinks off in short pauses.
2. **Width** symmetric about the frame centre, one line (house "Width"). Measure the rendered frame: an
   off-centre box was a real defect (research/02 C1).
3. **Whole page shown from its first word.** All words of the page are laid out from the start; the active word
   changes colour only (house "Active word"). Never build a line word by word in an auto-width box: every new
   word moves the old ones (research/06-critic-v3 Part 1).
4. **Hard cuts between pages.** No scale-in or fade per page. The only soft entry is a page that follows real
   silence, and it settles inside the house settle limit.
5. **Timing from `words.ts` of the real take.** Page on at first-word start − 2…3 f; the highlight ends at the
   word end; hold the page through pauses shorter than the house hold value. Never before the voice says it.
6. **The band mask.** Art behind the band is dimmed so the caption never fights detail; heroes never sit in the
   band (`art-direction.md` §5).
7. **One text per idea.** A label, title or number graphic never repeats the caption words on screen at the same
   time. If a graphic prints the spoken words, put it in the band for those words and skip the caption.
8. **Upload the `.srt` too** (from the same pages), for platform captions and accessibility.

## 2. The four systems

### A · "Ink line" (default, every short)
| Item | Spec |
|---|---|
| Face, size, case | the channel's caption face (default in house "Default system"), sentence case, slight negative tracking, tabular numerals |
| Fill | off-white; unspoken words at reduced opacity; spoken word at full in the channel's neutral highlight |
| Edge | a thick stroke in the scene's deepest tone with `paint-order: stroke fill`, plus one soft shadow; no box, no pill |
| Entry | hard cut; after silence only, a short opacity + small rise inside the settle limit |
| Use | always, unless B, C or D applies |

### B · "Key-term lift" (A + one marked word per idea)
| Item | Spec |
|---|---|
| Base | system A |
| The mark | the one technical noun of the sentence (coil, field, microsecond) takes the **meaning colour of its object** and a short underline that draws on in 12 f (`out`) as it is spoken |
| Limits | ≤ 1 marked word per page, and rarely (about one per few seconds) |
| Use | dense mechanism sections where the term is also drawn in the picture: the same colour links word and object |
| Never | marking adjectives or numbers; numbers are graphics in the title zone, not caption colour |

### C · "Hook headline" (the caption itself, grown)
| Item | Spec |
|---|---|
| Size, lines | house "Hook system" (bigger, heavier, up to 2 lines, tight line height and tracking) |
| Place | same font, same band centre as A; it is the caption, not a second text layer |
| Time window | house "Hook system" window only, then it steps down to A on the next sentence with a 12 f `io` scale (not a style swap) |
| Use | the hook sentence, when the picture behind is simple |
| Never | a second, different hook style elsewhere on screen; hide windows that switch systems on and off |

### D · "Paper" (archive, history, document worlds)
| Item | Spec |
|---|---|
| Face | a serif with real italics (Source Serif 4 or Literata, OFL, via `@remotion/google-fonts`), slightly smaller than A |
| Colour | ink on the paper world (e.g. #3B2F25 on sepia); unspoken words at reduced ink opacity; no stroke |
| Backing | a flat paper strip a little darker than the page, only if art passes under the band |
| Use | only while the scene itself is paper or engraving (the 1831 scene of the Decoded card short) |
| Never | serif "for elegance" on non-paper scenes; D and A on one frame |

Choose per section in `PLAN.md` ("Caption system" line per shot). Default A; C for the hook; B for named
mechanism terms; D only inside a paper world.

## 3. Writing the pages (by hand, from `words.ts`)

1. Pages hold the house word and character limits, one line, split **by meaning**: a page is a phrase you could
   say on its own.
2. Never end a page on a function word: by, the, of, to, a, an, and, would, is, in, on, for, with, your.
3. Write the breaks by hand for the whole script. It takes 10 minutes and beats any rule (research/06-critic-v3).
   Example: `Your bank card | has no battery | So how does it | talk to the machine?` is wrong (page 3 ends on
   "it"); `Your bank card | has no battery | So how does it talk | to the machine?` is right.
4. Display text comes from `display.json`: numbers as digits ("13 million"), real symbols (µs, ×, −, °, en dash),
   units next to their number.
5. No full stop at the end of a page; keep `?` and `…`.
6. Each page stays on screen for at least the house page time; merge two short pages rather than flash one.
7. CAPS in the voice text (for stress) are not CAPS in the caption; captions stay sentence case.
8. Check the page list with the scripted check in `review.md` §5 (length, last word).

## 4. Safe zones

All zones are in house-numbers "Layout": the top safe zone, the caption band, the floor, the right rail, the
edge margin. For captions this means:
- the band never moves and its bottom edge stays inside the house limit;
- no caption or label sits under the right rail in the lower part of the frame (both apps draw buttons there);
- nothing readable below the house floor limit (title, channel name and description cover it);
- the 2-line hook (C) is measured at its widest page on the real frame.

Platform overlays move between app versions; the house values are the kit's measured compromise. If a channel
finds a new overlap, change house-numbers, not this file.

## 5. Typography for mobile (all on-screen text)

| Item | Rule |
|---|---|
| Size | readable text and titles at the house sizes ("Readable text elsewhere") |
| Contrast | at the house ratio against what is behind (the stroke counts); test on the brightest frame |
| Weight | one weight per system; emphasis by colour, never by weight, size, box or bounce |
| Numerals | tabular figures for anything that changes |
| Symbols | real ones: µs, ×, −, °, –; never "x" for times or "-" for minus |
| Line | one line; two only in C |
| Titles | one title style per short (in the title zone), the same face family as the captions |

## 6. Never

- Word-by-word build in a centred auto-width line; a pill or box that resizes.
- Per-word scale, bounce, pop, shake or rotation; emoji; rainbow highlights; highlight by weight or size.
- All caps body captions; a second caption size inside one sentence.
- Captions that blink off in short pauses; hide windows that switch captions off for big type.
- Captions under the right rail; captions that move between pages.
- The same word as a caption and a label at the same time; five type styles in the first seconds.
- A caption that appears before its word.

## 7. A channel's own caption identity (so captions stop looking like every AI short)

The house geometry (band, width, page rules, timing, colour-only active word) is fixed for every channel. The
**look** inside that geometry is designed once per channel, at channel start or when the owner rejects the
captions, and written into `CHANNEL.md` as a "Caption identity" block (overrides go in its "Overrides" section,
per house-numbers).

**Design it in this order:**
1. **The face.** Pick a face with a character that fits the channel's voice, licensed for video (OFL via
   `@remotion/google-fonts`). It must have a heavy weight, tabular figures, the real symbols and open shapes that
   survive 360 px. The house default face is a safe fallback, not an identity. Try 3 candidates on the test sheet
   (below) and mark "my pick".
2. **The edge.** Tie it to the world, not to a template: the stroke takes the scene's deepest tone (so it changes
   with the colour script), or a hard offset shadow falls in the direction of the short's one key light.
3. **The highlight.** One neutral highlight for the whole channel (spoken word), kept apart from the picture's
   meaning colours. Unspoken words dim by a fixed amount.
4. **The key-term mark (system B).** The channel's mark shape (underline, under-bar, corner ticks) and how it
   draws on (from the first letter, in reading direction).
5. **The hook step (system C).** How the hook headline steps down to A (scale on `io`, never a swap).
6. **One signature detail.** Small, consistent, meaningful: for example the shadow that follows the key light,
   or units set smaller than their number. One, not three.
7. **Paper or alternate worlds.** Which system D face the channel uses, if any.

**The test sheet (before the owner sees it):** 6 real pages of the next script, on 3 frames of the short (the
darkest, the busiest, the brightest), at full size and at 360 px wide, next to the same pages in a generic
default (white heavy sans, black outline, yellow highlight). If the two columns are hard to tell apart at 360 px,
the identity failed; change the face or the edge, not the geometry. Show the owner the sheet with "my pick".

**Record in `CHANNEL.md`:** face + weight, fill, dim level, edge (stroke tone rule or shadow rule), highlight
colour, key-term mark, hook step, signature detail, system D face. Every short of the channel uses the block
unchanged; a change is a channel decision, logged with the owner's words.

Example block (shape only; the values are the channel's own):
```
## Caption identity
Face: <OFL face>, <heavy weight>, sentence case, tabular figures   (override of the house default face)
Fill / dim: off-white / unspoken at a fixed lower opacity
Edge: stroke in the scene's deepest tone (follows the colour script)
Highlight: <one neutral colour>, spoken word only; never a picture meaning colour
Key-term mark (B): under-bar in the term's meaning colour, draws from the first letter, 12 f `out`
Hook step (C → A): 12 f `io` scale, same band centre
Signature detail: units set smaller than their number
Paper face (D): <serif>, ink on the page colour
Approved: <date>, owner: "<exact words>"
```

## 8. The phone-sheet check (stage 9 and 11)

Run `tools/review_kit.py` on the render (`review.md` §4) and read `phone.jpg` (360 px wide, 1 fps) plus the
style-frame phone sheet. Check, page by page:
1. Every page reads in one glance at 360 px; no word under the right rail; nothing below the floor limit.
2. The band sits at the same height on every frame (lay two sheets over each other, or compare the text
   baseline across tiles).
3. No page jumps sideways between frames of the same page (whole-page layout, no re-centring).
4. Contrast holds on the brightest and busiest backgrounds.
5. No caption duplicates a label or title on the same frame; no text before its word (spoiler check,
   `review.md` §5).
6. The hook (C) steps down to A cleanly; D appears only inside the paper world.

## Traps
- "Fixing" jitter by building words one at a time with hidden words still taking space: the box goes off-centre.
- A title graphic and the caption saying the same words at once ("GONE" stamp + "Gone." caption).
- Pages split by word count ("lose you by"); pages under the house page time in fast speech.
- A highlight colour that is also a meaning colour in the picture: the viewer reads it as meaning.
- Changing the caption face per short "for variety": variety lives in the picture; captions are the channel's
  identity and stay constant.
- Estimated word times: captions drift against the voice. Only the real take's `words.ts`.
- Approving captions on a full-size frame only: the phone sheet is the real test.

## Verify before you move on
- [ ] One track, one band, symmetric width, measured on the rendered frame.
- [ ] Whole page shown from its first word; active word by colour only; hard cuts.
- [ ] Pages written by hand: by meaning, within the house limits, no function word at the end.
- [ ] Systems per section in PLAN.md: A default, C hook window only, B rare, D only in paper worlds.
- [ ] No caption under the right rail or below the floor limit; contrast at the house ratio on the brightest frame.
- [ ] No duplicate text, no text before its word.
- [ ] The channel's caption identity block is in `CHANNEL.md` and used unchanged.
- [ ] Phone sheet read page by page.
