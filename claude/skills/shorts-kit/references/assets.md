# Assets: find real, licensed, good pictures and make them look designed

Stage 7 in `workflow.md`. Evidence: `research/06-assets-sourcing.md` (sources tested 2026-12-07) and
`research/02-owner-feedback-and-lessons.md` §B6. Numbers (hero size, edges, layers) come only from
`house-numbers.md`.

## 1. Why the agent failed before (read this first)
The owner said it twice: "you are not even using images, web search, real images" and "terrible at finding
relevant images, assets". Three causes:

| Cause | What happened | Fix |
|---|---|---|
| Searched in the viewer's words | Openverse "dot projector": 3 of the top 5 were an office building. "GPS satellite": phone screenshots | Search in the **engineer's words** (§4). Commons "GPS Block IIIA" gave 5 of 5 real public-domain photos |
| Never looked | Picked the first hit by its title | Put every hit on **one contact sheet** and open it with Read (§6) |
| Drew everything in code | Face ID and bank card: "all pictures drawn in code" | Real references for every object; real images on screen where reality is the point (§5) |

Also from the log: an unchecked first hit (an old portrait with estate-rights risk), and stickers pasted on
top of the art ("added badly"). Check the licence on the file page; integrate, never paste (§8).

## 2. Licence rules for a monetised channel
Treat every monetised YouTube Short and Reel as **commercial use**.

| Licence | On screen? | What you owe | `asset_hunt.py` tag |
|---|---|---|---|
| Public domain, CC0, PDM, US-government work (NASA, US patents) | Yes | Nothing (credit anyway: "Imagery: NASA") | `ok` |
| CC BY | Yes | Credit line: title, author, source, licence in the description | `credit` |
| CC BY-SA | Yes, with care | Credit. A file you **modify** (recolour, cut out, trace) stays BY-SA. Prefer unmodified, or reference only | `credit+SA` |
| CC BY-NC, BY-NC-SA, BY-ND (iFixit is NC-SA) | **No** | Reference only, never on screen | `reference only` (red) |
| Pexels / Pixabay / Unsplash / Coverr licences | Yes | No credit needed. Logos, brands and people in the shot are NOT cleared | by hand |
| ESA | Only items marked CC BY-SA 3.0 IGO | Credit "ESA/..." and share-alike | by hand |
| Logos and trademarks | Only nominative use, from the official brand kit | Brand rules. Channel default lives in `CHANNEL.md` (Decoded: no brand logos) | by hand |
| AI-generated | §5, last resort | Tool terms; platform labels in `posting-analytics.md` | - |
| Unknown or "check page" | No, until the file page says otherwise | - | `check page` (purple) |

Two rules always apply:
1. Confirm the licence and author on the **file's own page**, not only in the API field (API metadata is
   community-entered and can be stale).
2. No file enters the project without the owner's OK (name, source, size, licence).

## 3. Sources: what each is good for
| Source | Best for | Licence | Key / account | Gotchas |
|---|---|---|---|---|
| **Wikimedia Commons** | Real-object photos, teardowns, official US-gov photos, diagrams, SVGs. Best single source | Per file (`LicenseShortName`) | None. Send a descriptive User-Agent; one request at a time | Add `filetype:bitmap\|drawing` or PDFs fill the results. A Wikidata item's Commons category (P373) is often cleaner than search |
| **Openverse** | Fast wide pass over Flickr, museums, Commons | Per item; `license_type=commercial,modification` drops NC and ND | None (100/min, 1000/day) | Re-lists Commons files (the tool deduplicates). Gives 504 now and then (the tool retries once) |
| **NASA Image Library** | Spacecraft, Earth, launches, ISS; also video | Generally not copyrighted in the US; credit NASA | None | Insignia and logotype are protected. Some items carry third-party copyright in the description. Ask "who owns the object?": GPS is the US Space Force, not NASA |
| **Smithsonian Open Access** | Historical objects, patent models, 3D scans | CC0 per **media item** (`usage.access`) | api.data.gov key in env `SMITHSONIAN_API_KEY` (owner sign-up, ask first). `DEMO_KEY` gives about 6 calls | Use `online_visual_material:true`; the `online_media_type` filter is ignored |
| **Poly Haven** | CC0 3D models, HDRIs, textures | CC0 | None | Model search is by name and tags only (`--polyhaven`). Also on the Blender MCP |
| The Met | Historical instruments | CC0 where `isPublicDomain` | None | Use `v1.1/search` (v1 retired 2026-10-01). Not in the tool yet |
| Google Patents (US) | Exact insides, already flat line art | US patent drawings: not under copyright (except a visible 37 CFR 1.71 notice) | None, by hand | A patent is ONE claimed design, not the shipped product. EP/WO figures: reference only |
| iFixit | Part order, proportions, colours | CC BY-NC-SA | None | NC: **reference only**, never on screen |
| FCC ID filings, datasheets, ISO summaries | Internal photos, exact dimensions | Varies | None | Reference only |
| Iconify / Phosphor / Lucide | Glyphs in chips and UI | Per set (Apache, MIT, ISC; `solar` is CC BY) | None | Icons are glyphs, never the hero. One set per short |
| Simple Icons | Brand marks when the script names a brand | CC0 project, trademarks not granted | None | Available does not mean allowed |
| ambientCG | PBR textures (metal, plastic) | CC0 | None | Textures only |
| Pexels / Pixabay | 1–2 s "reality anchor" footage | Stock licence | Account + key (ask the owner) | Mood shots, not internals. Pixabay music: check "Content ID registered" |
| Unsplash | Photos | Unsplash licence | Account | API terms require hotlinking: use the website by hand or skip |
| Sketchfab | 3D models | Per model; filter `license=cc0` or `by` | Download needs an account (ask) | "Editorial" and NC are not usable |
| Library of Congress | Historical photos | Per item | - | Scripted calls get a 403 bot challenge. Do not get around it; browse by hand or find the Commons copy |

## 4. Keyword expansion: three tiers before any search
Write 2–4 queries per beat, at least one from each of the first two tiers.

| Tier | Where the words come from | Face ID | Bank card | GPS |
|---|---|---|---|---|
| 0. Viewer words (never alone) | The script | "face unlock" | "tap to pay" | "GPS satellite" |
| 1. Engineer and part words | Wikipedia article and infobox, the patent title | "structured light projector", "TrueDepth camera", "flood illuminator" | "antenna coil", "card inlay", "dual-interface chip module" | "GPS Block IIIA", "GPS IIF" |
| 2. Patent and standard words | Patent claims, datasheets, standards | "VCSEL array", "diffractive optical element" | "ISO/IEC 14443", "13.56 MHz loop antenna", "RFID inlay" | "rubidium atomic frequency standard", "L-band antenna array" |
| 3. Context words | Teardown and museum language | "iPhone X teardown dot projector" | "contactless card opened", "card x-ray" | "GPS III launch" |

Tactics:
- Quote exact phrases, add the maker or the product generation, drop words that mean something else
  (a bare "dot" found a soap-opera uniform).
- Ask "who built or operates it?" and search **that** owner's archive.
- From the first good Commons file, open its categories and browse sideways. From the first good patent,
  copy its CPC class and "similar documents".
- Museum words differ: "telegraph key", not "morse machine"; "patent model" is a goldmine.
- Try the obsolete name for old tech and the local word for regional objects.

## 5. Decision tree: one beat at a time
Start from the shot list line: "viewer must see: <object or part>, <view>, <state>".

```
What must the viewer SEE in this beat?
├─ An abstract idea (time, signal, data)?        → DRAW in code (no sourcing)
├─ A brand or logo the voice names?               → official kit / Simple Icons + brand rules,
│                                                   else a generic shape (channel default in CHANNEL.md)
├─ A real object or its insides?
│    ├─ ALWAYS: gather 3–6 references (§7)
│    ├─ A flat 2.5D drawing shows it accurately?  → DRAW from the references (default for flat looks)
│    ├─ A public-domain line drawing fits
│    │    (US patent figure, NASA diagram)?       → SOURCE it; recolour only; credit the figure
│    ├─ Depth or rotation sells it
│    │    (exploded view, orbit)?                 → 3D: CC0 model (Poly Haven, Smithsonian, NASA) or R3F from refs
│    └─ "This is real" is the point
│         (a launch, a real device)?              → PHOTO or FOOTAGE ≤ 2 s; PD/CC0/CC BY/stock; graded to palette
├─ A texture or backdrop (metal, PCB, stars)?     → CC0 texture (ambientCG, Poly Haven, NASA), else generate locally
├─ Nothing passes the sheet after 3 tiers?        → DRAW from references; tell the owner what was missing
└─ AI image?                                      → LAST resort: textures, abstract backdrops, mood frames only
                                                    Never the object being explained, never a logo
```

Why AI is last: it invents parts (extra coils, impossible optics), drifts in style between shots, has no
copyright, and realistic AI images need a platform label. Hosted generators spend credits: ask first.

Footage beats drawing only when reality is the point: proof the thing exists, a 1–2 s grounding shot before
the drawn world takes over, or physics that is hard to fake (liquid, flame). It never carries the
explanation, never shows a person "endorsing", a readable brand, or someone else's screen.

## 6. The pipeline: search → look → score → ask → log
1. **Shot list.** One line per beat (above), written into the short's `PLAN.md` draft or `assets-licence.md`.
2. **Queries.** Three tiers (§4), 2–4 queries per beat.
3. **Hunt** (free, no OK needed: only JSON and thumbnails in memory):
   ```
   <whisper venv python> -I "$SHORTS_KIT/tools/asset_hunt.py" videos/<slug>/assets/hunt/<beat> "q1" "q2" "q3" --limit 8
   ```
   Add `--polyhaven` for 3D beats, `--dry` for JSON only. Output: `manifest.json` + `contact.jpg`
   (numbered tiles; licence line green `ok`, orange `credit`/`credit+SA`, red `reference only`, purple
   `check page`). A `WARN ... 429` from Smithsonian means the demo key ran out; the hunt carries on.
4. **Look.** Open `contact.jpg` with Read and really look at every tile. Fill these fields in
   `manifest.json` for each id:

   | Field | Values |
   |---|---|
   | `relevance` | 0 wrong object · 1 related · 2 exactly the part or view needed |
   | `quality` | 0 small (< 1000 px), blurry or watermarked · 1 fine as reference · 2 clean and high-res |
   | `licence_ok` | true / false (§2; red tiles are always false for on-screen use) |
   | `verdict` | `use` / `reference` / `reject`, plus a short `note` |

   On screen needs relevance 2 AND quality 2 AND `licence_ok`. Reference needs relevance 2 only.
5. **Confirm.** Open the file page of every `use` pick. Re-read licence and author there. Look for a
   watermark, a visible brand, a person, a readable screen.
6. **Ask** (one message, answerable with "OK"):
   "Want to download 3 files: 1) <name>, Commons, 3848×2594, ~2.1 MB, CC BY-SA 4.0 (reference only)..."
   Download only after the yes, at original resolution, into `assets/raw/` (on-screen) or `ref/` (reference).
7. **Log.** One row per file in `videos/<slug>/assets-licence.md`:
   ```
   | Asset | File | Source page | Licence / credit | Use | Notes |
   | Opened contactless card | ref/card-antenna.jpg | https://commons.wikimedia.org/wiki/File:... | CC BY-SA 4.0, <author> | reference only | coil path; checked 2026-12-07 |
   | GPS Block IIIA photo | public/gps/block3a.jpg | https://commons.wikimedia.org/wiki/File:... | Public domain (US gov), credit "U.S. Space Force" | on screen 0:12–0:14 | graded duotone |
   ```
   Then write the description credit line, e.g. "Imagery: NASA; U.S. Space Force; <title> by <author>,
   CC BY-SA 4.0 (Wikimedia Commons)". `posting-analytics.md` puts it in the YouTube description.
8. **Gate before render.** Every file under `public/` used by the composition has a row; no NC/ND on
   screen; every CC BY / BY-SA has its credit line.

## 7. Reference for accuracy (looked at, never shown)
Before drawing any real object, gather 3–6 references into `videos/<slug>/ref/` and list them in
`ref/ref-sources.md` with the URL and "reference only". Reference files may be NC (iFixit) because they
never reach the screen; they still need the owner's OK to download.

| Kind | Gives you |
|---|---|
| Teardown photos (Commons, iFixit) | Part order, real colours, proportions |
| Patent figures + "detailed description" | Layout and part names; counts and frequencies |
| FCC ID internal photos | Real boards and antennas of radios, readers, phones |
| Datasheets, standard summaries (e.g. ISO/IEC 14443) | Exact sizes and classes |
| Official product pages and support docs | Which generation has which part |
| Museum objects (Smithsonian, Met) | Historical beats |

Accuracy checklist per object (write the answers in `ref-sources.md`):
1. Part count. 2. Part order, front to back. 3. Proportions measured from a photo (ratios, not guesses).
4. Real material colours. 5. What moves and what doesn't. 6. One thing a specialist would check
(e.g. the coil hugs the card edge; the chip sits at the ISO contact position).

A patent shows one claimed design: cross-check it with a teardown photo before saying "your phone does this".

## 8. Integration: real assets must look designed, not pasted
A rectangle photo dropped on the background is the "pasted sticker" the owner rejected. Every real asset
gets at least the first three steps.

| Step | How | Why |
|---|---|---|
| 1. Cut out | Remove the background (mask or a clean alpha PNG); keep a soft 1–2 px edge | The object lives in the world, not in a box |
| 2. Grade to the palette | Duotone (shadows → the channel's dark, highlights → its accent) or desaturate + tint; match black level and contrast | One look across drawn and real elements |
| 3. Frame it | Hero size and edge margins from `house-numbers.md`; crop to the part the voice names; no tiny photo in a big empty frame | One clear picture per idea |
| 4. Light it into the scene | A rim or glow from the scene's key light; a contact shadow; same grain and blur as the drawn layers | It sits on the same floor as everything else |
| 5. Give it depth | Put it on its own plane; parallax against the background and foreground layers; camera moves to it | Meets the depth rule; static photos die on screen |
| 6. Hand off | Morph or match-cut between the real photo and the drawn version (photo → line art → animated parts) | "This is real" then "this is how it works", in one world |
| 7. Annotate in the house style | Callouts, labels and captions from the channel's system, timed to the voice | No spoilers: a label appears only after its word |

Footage: trim to ≤ 2 s, grade like a still, slow push or parallax, never a readable brand or a stranger's
face. BY-SA files that you cut out or recolour stay BY-SA: log them so.

## 9. Traps
- Searching only in the viewer's words, then giving up and drawing a generic shape.
- Taking the API's licence field as final; skipping the file page.
- Using an NC image "just for 1 second". NC is never on screen in a monetised short.
- NASA logo, the "meatball", or a brand mark sneaking into a public-domain photo. Crop or reject.
- A patent figure shown as "how your phone works" without a teardown cross-check.
- Copying Unsplash files into the project (its API terms require hotlinking).
- Downloading before the owner's OK, or a sign-up "to get a key" without asking.
- Working around a block (LoC bot challenge, a denied download). Report it instead.
- AI image for the object being explained. Wrong parts break the "no wrong facts" rule.
- A photo on a plain background with no grade, no shadow, no parallax.
- Printing the Smithsonian key. The tool reads it from the env and never prints it; so must you.

## 10. Verify before you move on
- [ ] Every beat has a shot-list line and a decision (§5) with a reason.
- [ ] Each beat that shows a real object ran `asset_hunt.py` with tier 1 and tier 2 queries.
- [ ] Every `contact.jpg` was opened and every tile has relevance, quality, licence_ok, verdict.
- [ ] Every `use` pick's licence and author were re-read on its file page.
- [ ] The owner said OK to the download list (name, source, size, licence), logged in `NOTES.md`.
- [ ] `assets-licence.md` has one row per file; `ref/ref-sources.md` lists every reference.
- [ ] No NC/ND/unknown file on screen; every CC BY/BY-SA has a credit line ready for the description.
- [ ] "All drawn in code" for a real object has a written reason (nothing passed after 3 tiers).
- [ ] Integration plan per on-screen asset (cut out, grade, frame at least) is in `PLAN.md`.
