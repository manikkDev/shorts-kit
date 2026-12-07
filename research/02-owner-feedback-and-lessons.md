# 02 · Owner feedback and lessons (everything we already learned)

Mined on 2026-12-07 from: 13 session transcripts (2026-11-27 → 2026-12-07, ~210 human messages, 86 of them plain
approvals), 25 memory files, `channel-system/decoded/research/01–06`, the `decoded-shorts` playbook, DECODED-POSTING,
the channel CLAUDE/BRAND/FORMAT/HOOKS docs, the 5 short-form video folders and `tools/`.
Paths below are relative to `D:\Adobe Pr Exports\Ai Edits\` unless they start with a drive.

Two projects fed these lessons:
- **Long form** "Throw Food for Anime" (TFFA, 16:9, 60 fps, Premiere timeline, Nov 27 – Dec 1). Most motion-taste lessons.
- **Swertz Decoded shorts** (9:16, 60 fps, Remotion + ElevenLabs + Buffer, Dec 5 – Dec 7): demo "0.1+0.2" (killed),
  GPS/Einstein (posted as v6), Face ID (v2), contactless bank card (v2).

Trend that matters for the kit: the first short needed 6 versions and ~21 h; Face ID and bank card needed 2 versions
and ~1 h 25 min each, and their only change requests were **audio** (music mood, one SFX). The gates that fixed story
and picture work. What is left: generic feel (captions, SFX, assets, animation) and sound choices.

---

## A. Owner taste profile

### A1. What the owner accepts (approved without changes or with praise)
- **A clear picture per idea.** "We need a visual representation so the users can understand." Face ID (dots bending
  on a face, split eye/IR view, exploded phone top) and bank card (torch through card shows the coil, field loops,
  1831 paper scene) were approved first time on picture.
- **One continuous world with depth and a moving camera.** TFFA Block 2 (screen on a 3D plane inside a dark room, one
  camera travelling between parts) was the bar; GPS v6 "one tall world: phone → city → sky → orbit" was approved.
- **Real things large in frame:** real footage in real colours, real logos/icons, real UI rebuilt from footage,
  the creator's own clips. "Show the part where I throw the food … instead of this shitty grey video."
- **Simpler, clearer version over a "more continuous" critic rebuild** (TFFA Zone C v1 chosen over v2).
- **Natural, short script**: GPS v3 ("the first ever one") style: one idea per sentence, talks to "you", light on
  numbers, ~120–130 words, ~50–58 s. Plus one plain line saying what the famous person found.
- **Human, expressive voice** that "builds hype": Declan Sage on eleven_v4 with a rising energy curve was approved
  every time ("Voice OK").
- **Dark, techy ambient music** (Face ID v2 "Ambient Technology IDM", bank card "Sound of Magnet (Dark Atmosphere)").
- **A recommendation, not a menu.** The owner almost always takes the option marked "my pick" (topic A, hook 1,
  music 1, voice 1). Give 2–3 options with one marked.
- **Honest status.** GPS v6 was sent with "did not pass our strict check, here is why" and the owner said
  "Approve as is". Honesty did not cost an approval.

### A2. What the owner rejects (each one happened, most more than once)
- "Looks ass / soo ass / lame / plain / low effort / made in a hurry / generic / slop" (8 explicit "ass" rejections,
  "professional" asked for 20 times, "advanced" 16, "best possible" 14, "think like a professional motion designer" 8).
- Plain or empty frames: tidy slides, small elements, one object on plain paper, big dead space, flat single-colour
  shapes, cross-fades, pop-in stickers with no flow.
- The opposite too: **spectacle that hides the idea** ("space tour", 3D in wrong perspective that snaps, "lots of
  unnecessary lines", HUD clutter, "too complicated").
- Repetition: "don't use the same spotlight thingy, it feels repetitive."
- Text that runs ahead of the voice ("revealing what's coming next when I didn't even tell about it").
- Restyling the owner's footage (grey grade), uncropped private desktop, unnecessary b-roll the owner did not place.
- Captions that sit off-centre, jitter, or "don't feel right"; later "captions are also so ass".
- Childish/bright music ("feels like I am watching Cocomelon"); a click+chime that "doesn't fit"; a swelling boom
  "too loud, like a beat drop".
- Robotic TTS ("no proper natural flow, doesn't sound real", Kokoro); a voice that sounds "like some AI".
- Confusing wording in the hook ("your phone would be 11 km off": "is it stolen? magically left behind?").
- Scripts that explain too much (v5: rulers, −7/+45 split) or never say why the famous name matters (v3).
- Low-effort caution: "what do you mean I can't post it? … stop doing it with low efforts" (free-plan licence was
  over-stated; the owner had checked it: non-monetised + credit is allowed).

### A3. The owner's words, paraphrased (non-native English; meaning matters more than wording)
| Owner said (paraphrase) | What it means for the kit |
|---|---|
| "Think like a professional motion graphics designer, use all skills/plugins, don't take shortcuts." | Every short needs a written art-direction plan and visible craft (depth, camera, detail), not defaults. |
| "Plan everything first, then ask me, then only implement." | Plan → owner OK → style frames → OK → build. Never build past an unapproved step. |
| "Spend your time researching … this is one-time research so we know how to create shorts daily." | Reuse research files; never re-research the same thing; extend them. |
| "It shouldn't be overwhelming where we lose a lot of credits … optimal and no compromises." | Gate every paid step; quality from planning, not from re-takes. |
| "I don't want to do all the hard work." / "You decide whatever is the best." | Default to the agent's best choice; ask only real decisions. |
| "Why did you stop?" / "How long will it take?" / "wth it's still rendering?" | Keep working in-turn, give progress and a time estimate. |
| "Are they actually really necessary?" | Build only what the current video needs. |
| "You are terrible at finding relevant images, assets." / "You are not even using images and web search." | Asset hunting must be a real, gated step with a shot list. |

### A4. Communication preferences
1. English is the owner's second language: simple words, short sentences, numbered steps, no idioms. They write
   long run-on prompts with many asks in one message; restate the asks as a numbered list before acting.
2. They answer with short button-style replies ("Yes, hook 1", "Voice OK, music 1", "Approve"). Offer choices that
   can be answered this way, with a recommendation.
3. They want proactive progress: what is done, what is next, how long. They dislike the agent ending its turn while
   background work runs.
4. They want honesty about limits ("I can measure the voice, not hear it"; "the critic gate did not pass").
5. Big files: anything over ~30 MB does not preview in chat; say "open it in the desktop app" or send a light proxy.
6. They swear casually when frustrated; treat it as a severity signal, not hostility.
7. Privacy: never print their email, tokens, real name; their desktop recordings are private (crop).

---

## B. Every distinct failure, grouped by area
Recurrence: **x1** once, **x2–x3** repeated, **xN** chronic (4+ times or across both projects).

### B1. Story / script
| # | What happened | Root cause | Rule that prevents it | Rec. |
|---|---|---|---|---|
| S1 | Demo "0.1 + 0.2 ≠ 0.3" (Kokoro, terminal world) rejected: "topic not good, script so lame, not interesting". | Topic chosen for the agent's comfort (coding) not for a general viewer; no hook/story research. | Topic gate: everyday object/tech the viewer owns, one surprising true fact, one clear picture; 3 candidates with "why it can go viral". | x1 |
| S2 | GPS v3: Einstein named in hook and outro but his role never said; "thank Einstein" hollow. | Script written from facts, not from the title's promise. | "Name the idea": if a person is in hook/title, one plain sentence says what they found and how it is used. | x2 |
| S3 | GPS v5 script "still ass … getting a lot into details". v3 was preferred. | Over-correction after a critic: added every mechanism (300 m ruler, −7/+45). | One idea per short; ≤ ~130 words; cut side numbers; each sentence one idea; keep v3-style natural flow. | x1 |
| S4 | GPS v1–v3 had filler ("Here's the secret", "Sounds like nothing"), a 3.3 s fake FOLLOW button, 10 km vs 11 km mismatch, "FAST/DAY" read as speed. | No fact-consistency or filler check. | facts.md single source; one figure used everywhere; ban AI tells ("Here's the secret", "Did you know", "Imagine"); CTA ≤ 1 s voice or tag. | x1 |
| S5 | Script was never explicitly OK'd before the first GPS voice; owner only picked a voice ("1"). | Script and voice approval merged into one question. | Separate gate: script.md with 2–3 hooks → owner says "Script OK / hook N" before any credit. | x2 |

### B2. Hook
| # | What happened | Root cause | Rule | Rec. |
|---|---|---|---|---|
| H1 | GPS v4 hook "confusing … not simple to understand like before". | Hook written for accuracy, not for a 2-second read. | Hook = 6–10 plain words, understood in 2 s by a 12-year-old; stakes for "you" + one number. | x2 |
| H2 | v6 draft "your phone would be eleven kilometres off" read as the phone moving. | Abstract consequence, no picture. | Hook must describe something the viewer can SEE ("Maps would show you in the wrong place") and the frame shows it at the same time. | x1 |
| H3 | GPS v3 first 2 s: static archive photo, 0.5 s silence, problem appears only at 2.1 s. | Opened on the subject, not the consequence. | Frame 0 bright and already moving; voice starts ≤ 0.2 s; consequence on screen at frame 0. | x1 |

### B3. Voice
| # | What happened | Root cause | Rule | Rec. |
|---|---|---|---|---|
| V1 | Kokoro voice "lame, no natural flow, doesn't sound real". | Free local TTS with no emotion control. | ElevenLabs eleven_v4 (fallback v3), Declan Sage, audio tags 6–10 per 160 words, ≤1 mood change per sentence. | x1 |
| V2 | Owner: "make it sound like a human, not some AI, build up hype". | Flat tag use, written-style sentences. | Spoken-style script ("After one day? Eleven kilometres."), a planned energy curve per line, CAPS on 1–2 words. | x2 |
| V3 | GPS v4 and v5 takes were thrown away because the script/look was rejected after voicing (~1,770 credits); v3 take also discarded. | Voiced before the owner OK'd the final script; built visuals before voicing (v4 waited on a plan purchase). | Order: script OK → voice_qa pre (free) → ONE take (generations_count 1) → post-check → owner listens → only then build. | x3 |
| V4 | Measured faults per take: lines 26–86 % faster than median (GPS v6 line 12 at 333 wpm; card lines at 265–279 wpm), one line +4.9 dB, sentences running together ("every single day"), planned pauses not landing (every take), takes outside 52–60 s. | eleven_v4 rushes short lines and ignores some pause tags. | voice_qa post flags; fix pauses free with voice_edit.py; re-take only RETAKE lines with context; send LISTEN timestamps to owner. | xN |
| V5 | Agent nearly told owner a take was fine where the checker hallucinated words ("thank you" in silence, "three-D" vs "3D"). | Whisper false positives. | Every RETAKE is verified against the alignment before spending credits. | x2 |
| V6 | Agent blocked on "wait for Creator plan" and over-stated the free-plan rule ("you can't post it"). | Over-caution. | Free plan: post non-monetised with "voice: elevenlabs.io" credit; Creator plan now bought, so use it; check plan with account_get_usage before voicing. | x2 |

### B4. Captions
| # | What happened | Root cause | Rule | Rec. |
|---|---|---|---|---|
| C1 | GPS v2 captions sat left of centre (box 45 px off; invisible unspoken words kept space). | Asymmetric safe-zone margin; reserved width for hidden words. | Caption box symmetric about x 540 (max width 700); measure the rendered frame. | x1 |
| C2 | v3 "fix" made it worse: line grew word by word and re-centred, jumping on every page; 5 type styles in 4 places in the first 7 s; pages 0.12–0.26 s; page breaks by word count ("lose you by"); captions blinking off in pauses; same word on screen 2–3 times. | Word-by-word build in an auto-width pill; HIDE windows; second "big word" system. | ONE caption track, fixed band (centre y≈1150–1200), 2–4 word phrase pages split by meaning, whole page shown at once, colour-only highlight, hard cuts, page ≥ 0.45 s, hold through pauses < 0.6 s, no duplicate text. | x3 |
| C3 | Owner on 2026-12-07: "captions are also so ass", "ass captions" even after the fixed system. | System is correct but looks like every AI short: Inter 800 + outline + one highlight. | Captions need a designed style per channel (type, weight, emphasis words, motion of emphasis) and a phone-size review; not just "safe". Research topic for the kit. | xN |
| C4 | Conflicting numbers in our own docs (playbook 72 px at y 1150; critic 78–84 px at y≈1200; 03 research says 140–155 words, playbook 120–133). | Docs grew separately. | One spec file owns caption numbers and word budget; others link to it. | x1 |

### B5. Motion, camera, composition
| # | What happened | Root cause | Rule | Rec. |
|---|---|---|---|---|
| M1 | TFFA intro styles A/B/C "look ass"; GlassVS "very plain"; ArenaVS "needs realistic polish, human-made, readable, don't overdo". | No reference, no art direction; defaults. | Art-direction step with references and 6 style frames before any build. | x3 |
| M2 | TFFA Zone A "Build Log": passed the critic (all 8s) yet "lacks professionalism". | Rule-compliance ≠ craft: small elements, empty frame, no camera, no depth. | Bar = designed world, bold type scale, layered frames, real camera; critic scores are not the owner's taste. | x2 |
| M3 | TFFA Blocks 5–7 "made in a hurry, no smooth flow"; flat cards and chips popping in and out. | Quality fell as the agent sped up. | Every block: one continuous flow (elements hand off, morph, travel), anticipation/overshoot, motion blur on fast moves, check in-betweens. | x2 |
| M4 | GPS v4 "space tour": 3D models in odd perspective snapping to normal, many unnecessary lines, trash map, too complicated. | 3D spectacle chosen over explanation. | 3D only where it makes the idea clearer; picture-first explainer; "would a 12-year-old get this frame?" | x1 |
| M5 | GPS v5 flat paper look "low effort": one object on plain paper, flat single-colour shapes, cross-fades, no secondary motion, school bar charts. | Over-correction to "simple". | Simple ideas, rich craft: world + 3-tone shading + 3 parallax layers + motivated transitions + secondary motion. | x1 |
| M6 | GPS v6 critics (12 runs, all "reject" 6.9–7.6): static camera, empty lower half, small elements, "later means farther" not visible. | Composition not designed for 9:16; changes happen in place. | Design the lower half per shot; camera moves to the change; hero ≥ 40 % of frame. | x2 |
| M7 | GPS v3: 3D world dimmed to 30–42 % for 34 of 57 s; 19 s of dark slide deck; same slow orbit for 29 s; every transition a 1–2 s ease + dim. | HUD-over-dark-ball habit. | World brightness ≥ 0.75; cards in the top third; 10–16 camera beats; nothing static > 1.5 s. | x1 |
| M8 | Demo critic: 60 % empty grid in the hook; active line clipped off the right edge on the key beat. | No safe-area/fit check on the active element. | Active element always fully in frame and ≥ 140 px from edges; check the exact beat frame. | x1 |
| M9 | Same-look risk across shorts (YouTube inauthentic-content policy). | Copying the previous short's look. | Copy architecture, not look: each short new opener, palette accent, metaphor, structure. | x1 |
| M10 | Generic "AI HUD kit": glass panels with mono labels, count-ups on every number, digit scramble, rubber stamps, same spring pop on every element. | Template reflexes. | Ban list in the kit; motion by meaning (snap = fact, slow ease = wonder, one hit = twist). | x2 |

### B6. Assets and images
| # | What happened | Root cause | Rule | Rec. |
|---|---|---|---|---|
| A1 | "You are not even using images, web search, real images" (TFFA); "terrible at finding relevant images, assets" (Dec 7). | Agent defaults to drawing everything in code (Face ID and card: "all pictures drawn in code"). | Asset step per short: shot list → search (PD/CC0/official press kits) → licence log → owner OK for downloads (name, source, size). | xN |
| A2 | TFFA first blueprint used invented placeholder shapes ("ass"). | No real reference. | Real things only: real UI, real product shapes, real footage. | x2 |
| A3 | Einstein photo: first Wikimedia hit (1947) had estate-rights risk; NASA links moved. | Unchecked first result. | Check the licence page, not the search result; prefer PD with a clear reason. | x1 |
| A4 | Downloads denied by auto-mode (yt-dlp pip) and connector limits (GitHub connector 403). | Tool permissions. | Ask before installs; never work around a denial; use `gh` for repos. | x2 |
| A5 | Swertz PNG stickers added badly. | Decoration. | No mascot/stickers unless integrated professionally; default off. | x1 |

### B7. Colour / look
| # | What happened | Root cause | Rule | Rec. |
|---|---|---|---|---|
| L1 | Grey-graded the owner's gameplay to highlight one object (critic idea): "shitty grey video". | Critic suggestion applied without OK. | Never restyle the owner's footage; critic ideas that change the look need OK. | x1 |
| L2 | GPS v3 colour code broken (cyan "slower", amber captions, red "WITHOUT"). | Accents used for decoration. | Colour = meaning, written per short; one caption highlight colour. | x1 |
| L3 | Dark muddy frames, brown "dirt" background, night side muddy. | Dark palettes + compression. | Bright key subject, rim light, light grain, CRF ≤ 16 master. | x2 |

### B8. SFX
| # | What happened | Root cause | Rule | Rec. |
|---|---|---|---|---|
| X1 | Face ID v1: unlock click + chime on "opens with one look" "so bad, doesn't fit". | Literal UI sound on a quiet, emotional end line. | No SFX under the last line/payoff unless planned and approved; emotional lines get silence or music only. | x1 |
| X2 | Bank card v1: "micheal-bay-hit" boom after "To answer" "too loud, like a beat drop". | The file swells 1.5–4 s after its start and lands on the next sentence. | Measure each SFX envelope (RMS per 0.5 s); nothing loud lands on the next voice line; use a short soft thump (~0.7 s, ~−16 dB). | x1 |
| X3 | Dec 7: "ass … sfx" in general; research 03 warns "a whoosh on every cut, same pack every video". | Same kit (Kenney/Freesound CC0 + gen-sfx) reused; one SFX per visual hit by rule. | Fewer, designed sounds; vary per short; layered sound design plan in PLAN.md; owner hears the mix before approval. | x2 |
| X4 | TFFA: SFX rendered with the owner's voice inside; owner already had voice on the timeline. | Delivery format. | For editor timelines deliver video-only + SFX stem. | x1 |

### B9. Music
| # | What happened | Root cause | Rule | Rec. |
|---|---|---|---|---|
| U1 | Face ID v1 track ("Curious Mind") "feels like Cocomelon". | Agent cannot hear; picked by metadata ("curious"). | Decoded music: dark/techy ambient only, never bright/playful/"curious"; owner picks from 3 links before download; check "Content ID Registered" is off. | x1 |
| U2 | Agent measured tracks (tempo, energy, brightness) instead of listening. | No ear. | Present options with mood words + link; owner listens; log in assets-licence.md. | x2 |

### B10. Mix and master
| # | What happened | Root cause | Rule | Rec. |
|---|---|---|---|---|
| K1 | `loudness.py` (ffmpeg-skill) fails under `python -I`; first pass landed −14.8 LUFS. | Tool quirk / limiter. | Two-pass ffmpeg loudnorm to −14 LUFS, −1 dBTP; verify with a measure pass. | x2 |
| K2 | Face ID v2 peak −0.9 dBTP (over target). | Limiter headroom. | True-peak check is a gate, not a note. | x1 |
| K3 | Agent never heard any mix ("I haven't listened to the mix myself"). | No ear. | Owner hears every mix before approval; flag the loudest moments with times. | xN |

### B11. Render and PC safety
| # | What happened | Root cause | Rule | Rec. |
|---|---|---|---|---|
| R1 | PC froze ~20 min, hard power-off (WhisperX large-v3 + Roblox Studio on 16 GB RAM). | Heavy job with no RAM guard. | Every heavy job via `safe-run.ps1`; faster-whisper turbo int8 (~2 GB); never two heavy jobs. | x1 (catastrophic) |
| R2 | Full renders killed by RAM; owner won't close apps ("we can't do this every day"). | Remotion full render RAM spikes. | `render-chunks.ps1` (60–150 frame chunks, fresh process, waits for RAM, retries). | x3 |
| R3 | Renders slow; stills cost ~12 s/frame. | One browser per frame. | `stills-batch.mjs` one browser: ~1.5 s/frame; audio-only changes = remux, no picture render. | x3 |
| R4 | GPU black frame at 9.4 s (shader NaN + bloom); Earth missing (frame drawn before mesh mounted). | Async 3D loads, postFX. | Gate frame 0 and every chunk start; scan every frame for black/blank before delivery. | x2 |
| R5 | Replaced a file Premiere had imported → owner's export jittered. | Overwrite in place. | Always new file name, import, overwrite_clip. | x1 |
| R6 | Masters 118 MB > 100 MB posting limit; files > 30 MB do not preview in chat. | CRF ≤ 16 at 60 fps. | Make a posting copy (CRF 17, < 100 MB) and a small preview; never overwrite older versions. | x2 |
| R7 | Studio recordings choppy (15 fps unfocused, capture caps ~30 fps). | Window focus, tool cap. | Focus check ≥ 50 fps; slow-motion capture then retime to 60. | x1 |

### B12. Posting
| # | What happened | Root cause | Rule | Rec. |
|---|---|---|---|---|
| P1 | GPS v3 scheduled for 06:30, then pulled back to drafts when the owner found flaws. | Scheduled before a real final review. | Only "approve" of that exact vN file schedules; queue json `approved: true`. | x1 |
| P2 | `firstComment` rejected ("paid plan"); Buffer has no YouTube tag field. | Free Buffer plan. | Question line in caption; tags via YouTube upload defaults. | x1 |
| P3 | Buffer needs a public URL; GitHub connector cannot create repos (403). | Platform limits. | Host via `gh` + `decoded_host.ps1`, check HTTP 200, prune after both posts are "sent". | x1 |
| P4 | Only one post on day 1: "so we are only gonna post 1 video today?" | No stock of approved shorts. | Keep 3–4 approved shorts in the queue; 2/day is impossible without stock. | x1 |
| P5 | Daily top-up task needs the PC on and the app open. | Local scheduler. | Schedule 48 h ahead after each approval; report queue < 2 at top of the task message. | x1 |

### B13. Process and communication
| # | What happened | Root cause | Rule | Rec. |
|---|---|---|---|---|
| Q1 | Built without a plan (TFFA segment 1 "rushed", GPS v6 build started before a plan: owner stopped it). | Eagerness after an OK on a different step. | Plan → OK → style frames → OK → build, every short, no exceptions. | xN |
| Q2 | Endless critic loops: Zone A 8 rounds, then 7 more; GPS v6 12 critic runs that never passed 8.5 and still got "Approve as is". | Fixed numeric gate chasing small flaws; critic ≠ owner. | One critic pass on Opus per stage (style frames, v1), fix A/B items, show the owner. Owner taste overrides critic. Keep the pre-critic version for comparison. | xN |
| Q3 | Repeated re-prompts: "think like a professional", "no low efforts", "best possible" in ~20 messages. | Agent's default output read as generic. | Kit must make the craft bar the default (plan template, ban list, style frames), so the owner never has to ask. | xN |
| Q4 | Agent ended turns during background work; owner asks "why did you stop / how long / still rendering?". | Async habits. | Stay in-turn, report progress + ETA. | x3 |
| Q5 | Agent added unnecessary clips/components; built a 15-component graphics kit before the real video. | Speculative work. | Build only what this video needs; reuse later. | x2 |
| Q6 | Repeated `Request interrupted` and app quits mid-work; long sessions hit context limits (5+ continuation summaries per short day). | Huge sessions. | Handoff file + memory after each approved stage; one short per session when possible. | x3 |
| Q7 | Agent asked the owner to do work (export, re-record) or waited on purchases. | Low autonomy. | Do it yourself when tools allow; ask only for real decisions/approvals. | x2 |

---

## C. Revisions per short and cost drivers

| Short | Versions | What changed between versions | Voice takes (credits) | Full renders | Critic runs | Wall time |
|---|---|---|---|---|---|---|
| Demo "0.1+0.2" (Dec 5) | v1 → v2 → killed | v1 internal critic reject (composition 5); v2 rejected: topic, script, Kokoro voice, effort | Kokoro (free) | 2 | 1 | ~40 min, wasted |
| GPS / Einstein (Dec 5–6) | v1 → v2 → v3 → v4 → v5 (partial) → v6 | v1 internal (8 critic issues) → v2 sent → captions off-centre → v3 "looks good", scheduled → owner paused (opening captions, Einstein role) → 6 research agents + 22-point critic → PLAN-v4 (3D) built before voice → free-voice take → **v4 rejected** (space tour) → PLAN-v5 flat paper + script v5 approved, voiced → **script rejected** → script v6, hook clarified → voiced → build started without plan, owner stopped → PLAN-v6 + 6 style frames → build → 2 critic rounds × 6 groups all reject → "Approve as is" | 3 samples (351) + 4 full takes (~904 + ~886 × 3) ≈ 3,900; ~2,650 (68 %) thrown away (v3, v4, v5) | 5 full (v1, v2, v3, v4, v6) + many still sets | ~16 (1 + 1 big + 1 + 12 + style) | ~21 h incl. night |
| Face ID (Dec 6) | v1 → v2 | v2 = same picture, new music (v1 "Cocomelon"), no SFX on "one look" | 1 take (765) | 1 (+ remux) | 2 (style frames, v1 sheet) | ~1 h 25 min topic → approve |
| Bank card (Dec 6–7) | v1 → v2 | v2 = same picture, swelling boom replaced by short thump | 1 take (797) | 1 (+ remux) | style-frame critic + 3 critics (6.5/10) | ~1 h 25 min |
| TFFA long form (Nov 27–Dec 1) | intro style 5 rounds; Zone A 8 + 7 rounds; most zones 2–4 | see B5, B13 | owner's own voice | dozens of zone renders + patches | ~20 | 5 days |

ElevenLabs free plan: 10,000 credits → 4,526 left after 4 posted shorts (5,474 spent; ≈ 885 per full take of
~650 characters). Owner is now buying Creator (121k/month; ~82 shorts/month with re-takes; need ~60).

**Main cost drivers, biggest first**
1. **Approval out of order**: voicing before script OK and building before plan/voice OK (GPS v3/v4/v5) wasted ~2,650
   credits and three full builds. Fixed by the strict gate order in D.
2. **Critic loops with a numeric pass mark** the owner does not share (Zone A 15 rounds, GPS v6 12 runs). Time and
   tokens, not credits. Fixed by "one Opus pass per stage".
3. **Full picture re-renders for audio-only changes**: avoided on Face ID/card by remuxing the same premaster with a
   new mix. Keep `<slug>-vN-premaster.mov` for every version.
4. **Slow stills** (12 s → 1.5 s per frame after `stills-batch.mjs`) and RAM waits on 16 GB with Roblox/Premiere open.
5. **Context blow-ups**: 5+ continuation summaries per short day; lost detail between summaries.

---

## D. The current pipeline as actually practised (Face ID / bank card era)

| # | Step | Output | Gate | Notes / waste seen |
|---|---|---|---|---|
| 0 | Load `decoded-shorts` skill, read memory + last short's notes | - | - | Skipped early on → repeated mistakes. |
| 1 | Topic: 3 candidates with hook, fact + source, "why viral", different opener from last 3 shorts | `channel-system/decoded/topics.md` | Owner picks ("A: Face ID dots") | ~2 min. Works. |
| 2 | Fact sheet | `videos/<date-slug>/facts.md` | No unsourced number; myths listed | Works. |
| 3 | Script with 3 hooks, 120–133 words | `script.md` | `voice_qa.py pre` passes (free) + owner "OK, hook N" | Works. |
| 4 | Voice: check plan/credits → one take (`generations_count: 1`) → transcribe → `voice_qa.py post` → `voice_edit.py` post-fixes → send voice alone + LISTEN times | `voice/take1.mp3`, `*-fixed.wav`, `take1.qa.md` | Owner "Voice OK" | Checker false positives must be verified. |
| 5 | Music: 3 Pixabay options (not Content ID registered), recommendation | `music-options.md` | Owner picks; download needs OK | Agent can't hear; owner's ear is the gate. |
| 6 | Word times | `remotion/src/shorts/<slug>/words.ts` via `words_ts.py align` | `ESTIMATED = false` asserted in the mix script | Good guard. |
| 7 | PLAN.md: look name, palette with meanings, hero objects, shot list on real word times, camera per beat, transitions, SFX plan, build order, QA bar | `PLAN.md` | Owner "Plan OK" | ~2–5 min of owner time; prevents rebuilds. |
| 8 | Style frames (5–6 key shots, real captions) + 1 Opus critic, fix | `style-frames*.jpg` | Owner "OK, build it" | Best value step: catches look problems cheaply. |
| 9 | Build in groups; stills per group (`stills.ps1`); fix | comp `<Name>Short` | Self-check of in/hold/out frames | Where "generic" creeps in: default captions/motion. |
| 10 | Critic pass on contact sheet (Opus), fix A/B items | critic notes | One pass, no loop | - |
| 11 | Render (`render-chunks.ps1 -NoAudio`), premaster .mov | premaster | Frame scan: no black/blank | 5–15 min. |
| 12 | Mix (`sound/mix_<slug>.py`: voice + SFX cues on word times + ducked music) → two-pass loudnorm −14 LUFS / −1 dBTP → mux | `export/<slug>-v1.mp4` | Owner review | All v2s were audio-only fixes. |
| 13 | Owner change → vN+1 (remux if audio-only) | `-v2.mp4` | Owner "Approve" | Never overwrite vN. |
| 14 | Posting copy if > 100 MB (CRF 17) → `decoded_host.ps1` → HTTP 200 → Buffer YT short + IG reel at 06:30/19:30 IST → `list_posts` verify → queue json → memory | queue item `scheduled` | Only for the approved file | Titles credit elevenlabs.io while on free plan. |
| 15 | Daily 05:00 IST task prunes sent videos and tops up 48 h | report | Never approves anything itself | Needs PC on. |

Slow or wasteful in practice: steps out of order (GPS), critic loops, full re-renders for sound, stills before the
batch tool, waiting on purchases, long sessions; asset hunting is missing as a step (everything drawn in code);
caption style and SFX design have no owner-visible gate before v1.

---

## E. Tool inventory (`tools/`)

| Tool | What it does | Portable? | Keep / drop |
|---|---|---|---|
| `safe-run.ps1` | Runs a heavy command at low priority; refuses to start below `-MinStartGB` free RAM; kills it below `-KillBelowGB`. | No: Windows CIM perf counters. Needs a bash/psutil port for macOS. | **Keep** (port to Python + psutil). |
| `render-chunks.ps1` | Bundles Remotion once, renders in chunks (fresh process each), waits for RAM, retries, renders audio separately, ffmpeg concat. | No: PowerShell + safe-run. Logic is simple to port. | **Keep** (port). |
| `stills.ps1` (+ `remotion/scripts/stills-batch.mjs`) | Bundle once, render chosen frames in one browser (~1.5 s/frame), tile a sheet. | .mjs yes; .ps1 wrapper Windows only. | **Keep**. |
| `review_kit.py` | From a rendered video: 2 fps contact sheet, 360 px phone sheet, fast-motion strips, metrics.json. Fixed for vertical video. | Yes (Python + ffmpeg + Pillow; Consolas font fallback). | **Keep**. |
| `tile.py` | Tiles images into one sheet (ffmpeg drawtext crashes on this PC). | Yes. | Keep (tiny). |
| `transcribe.py` | faster-whisper large-v3-turbo on CUDA, int8_float16, word timestamps, ~2 GB RAM, 5.5 min in 16 s. | Partly: Windows venv/CUDA DLL paths; on Mac run CPU/int8 or mlx-whisper. | **Keep** (make device auto). |
| `voice_qa.py` | Voice gate. `pre`: script lint (digits, symbols, bad tags, long sentences, length). `post`: compares take vs script → RETAKE / POST-FIX / LISTEN + per-line wpm and loudness. | Yes (Python + numpy + ffmpeg). | **Keep** (core credit saver). |
| `voice_edit.py` | Free post-fixes: trim start, insert/remove silence with 5 ms fades, shifts word times. | Yes. | **Keep**. |
| `words_ts.py` | `estimate` (syllable-based times) or `align` (real take times) → Remotion `words.ts`; display.json maps spoken words to caption text (numbers as digits). | Yes. | **Keep**; forbid building final on `estimate`. |
| `sfx_stem.py` | Builds one SFX stem from a JSON cue list (roots, gain, pitch). | Yes (librosa/soundfile venv). | Keep (per-short `mix_<slug>.py` pattern supersedes it for shorts). |
| `decoded_host.ps1` | Copies an mp4 into the media repo clone, pushes via `gh`, prints raw URL; `-Prune` removes posted files and squashes history. | No: PowerShell; logic is git + gh. | **Keep** (port). |
| `tts_kokoro.py` + `kokoro/`, `kokoro-venv` | Local Kokoro TTS with `[1.2]` silence lines. | Yes. | **Drop** (owner rejected the voice); keep only as offline fallback note. |
| `zone-build.ps1`, `zone-patch.ps1` | TFFA zone render with grain + review kit; patch a frame range into a near-lossless master; sound-only re-mix without picture. | No. | Drop for shorts; keep the "patch a range / sound-only remux" idea. |
| `grey_keep_object.py` | Grey grade with one tracked object in colour. | Yes. | **Drop** (owner rejected the look). |
| `audio-venv`, `whisperx-venv`, `test/`, `tfull.json` | Environments and test data. | Rebuild per machine. | Kit ships a setup script, not venvs. |
| Outside `tools/`: `remotion/scripts/gen-sfx.mjs` (17 synthetic SFX), `src/lib/motion.ts` (closed-form springs), video `sound/mix_<slug>.py` pattern, two-pass ffmpeg loudnorm | Core craft utilities. | Yes. | **Keep**; move into the kit. |

---

## F. "Never again": 25 checkable gates

1. **Order gate.** Nothing is voiced before the owner says "Script OK / hook N", and nothing is built before
   "Voice OK" + "Plan OK" + "OK, build it" on style frames. Check: four OKs logged in the short's notes.
2. **Topic gate.** Topic is an everyday thing the viewer owns, one true surprising fact with a source, one clear
   picture, and a first shot unlike the last 3 shorts. Check: topics.md row filled for all four.
3. **Fact gate.** Every number on screen and in voice traces to facts.md with a URL; one figure per quantity.
4. **Hook gate.** Hook ≤ 10 plain words, describes something visible, has stakes for "you", and is understood in 2 s.
   Check: read it to a "12-year-old" test; no abstract consequence.
5. **Name-the-idea gate.** If a person/discovery is named, one plain sentence says what they found and how it is used.
6. **Length gate.** 110–133 spoken words, 45–58 s, sentences ≤ 12 words, no filler/AI tells (ban list).
7. **Voice pre-gate.** `voice_qa.py pre` prints "OK to generate" with 0 errors before any credit is spent.
8. **One-take gate.** `generations_count: 1`; re-take only RETAKE lines (verified against alignment); pauses fixed free.
9. **Ear gate.** The owner hears the voice alone, and later the full mix, with LISTEN timestamps. Never call a take or
   mix "perfect".
10. **Plan gate.** PLAN.md has look name, palette with meanings, hero objects, shot list on real word times, camera per
    beat, motivated transitions, SFX plan, asset list. Check: every beat row has a visual change.
11. **Style-frame gate.** 5–6 rendered key frames with real captions, one Opus critic pass, owner OK, before full build.
12. **Picture-first gate.** Every frame answers "what idea is this?" in one look; 3D only where it explains; no
    decorative lines, HUD labels or count-ups.
13. **Craft gate.** Per shot: ≥ 3 depth layers, camera moving into the change, nothing static > 1.5 s, secondary
    motion, motion blur only on fast moves, lower half designed (no empty half), hero fully in frame ≥ 140 px from edges.
14. **No-spoiler gate.** No text, number or label appears before its spoken word (check frames 3 frames before each
    word onset); zones end by closing the thought, never announcing the next.
15. **Caption gate.** One track, fixed symmetric band, 2–4 word meaning pages, whole page at once, colour-only
    highlight, hard cuts, ≥ 0.45 s per page, no duplicate words on screen, inside both apps' safe zones; checked on a
    360 px phone sheet. Style is designed per channel, not the default.
16. **Asset gate.** Each short lists real images/logos/footage needed, searched (PD, CC0, press kits), licence-logged in
    assets-licence.md, downloads OK'd by the owner (name, source, size). "All drawn in code" needs a reason.
17. **Real-things gate.** Owner footage is never restyled or regraded; private desktop never shown uncropped; no
    placeholder shapes where a real thing exists.
18. **Music gate.** Dark/techy ambient for Decoded; never bright, playful or "curious"; not Content ID registered;
    owner picks from 3 links.
19. **SFX gate.** Envelope of every SFX measured; nothing loud lands on the next voice line; no SFX on the payoff/last
    line unless approved; no "one per cut" spam; vary the set per short.
20. **Master gate.** −14 LUFS integrated, ≤ −1 dBTP (two-pass loudnorm, measured), 1080×1920, 60 fps, CRF ≤ 16 master,
    posting copy < 100 MB, every frame scanned non-black, last frame loops to frame 0.
21. **Version gate.** Exports are `<slug>-vN.mp4`, never overwritten; keep the premaster so audio-only fixes are a
    remux; keep the pre-critic version when a critic changes the concept.
22. **Critic gate.** At most one Opus critic pass per stage (style frames, v1); fix A/B items; no numeric pass mark
    loop; owner taste overrides critic.
23. **PC-safety gate.** Every heavy job via the RAM guard; renders chunked; never two heavy jobs; never overwrite a
    file another app has imported.
24. **Post gate.** Schedule only the exact file the owner said "approve" for; host URL returns 200; both Buffer posts
    verified with `list_posts`; credit line present when the voice plan requires it; queue keeps ≥ 2 approved items.
25. **Talk gate.** Simple words and numbered steps; restate the owner's asks as a list; give a recommendation with
    options; report progress + ETA; stay in-turn during background work; honest about what was not checked.

---

Not checked: the 417 MB TFFA session was streamed for owner messages and for Dec 5 assistant context only; earlier
TFFA assistant turns were taken from memory files and HANDOFF-2.md. Wall times use transcript timestamps (UTC).
Credit numbers are from the agent's own reports in the transcripts, not from the ElevenLabs dashboard.
