# House numbers (the ONE place every number lives)

Every other playbook, skill and template links here instead of repeating a number. When two sources disagree,
this file wins; fix the other file. A channel may override a value in its `CHANNEL.md` ("Overrides" section),
and only there.

## Format
| Item | Value |
|---|---|
| Frame | 1080 × 1920, 60 fps, square pixels |
| Length | 45–58 s spoken; file ≤ 59.5 s (YouTube blocks Content-ID-claimed Shorts over 60 s) |
| Words | 120–133 spoken words (Declan ≈ 135 wpm incl. pauses); sentences ≤ 12 words |
| Voice start | first word at ≤ 0.2 s; frame 0 is bright and already moving |
| Big question | opened by 3 s, answered at 70–85 % of runtime |
| Hook | ≤ 10 plain words; payoff line ≤ 15 words |
| Topic score | rubric max 45: make ≥ 32, park 25–31, drop < 25 (rubric in `ideas-strategy.md`) |
| Re-hooks | spoken re-hook every 6–10 s; picture change every 1.5–2 s (nothing frozen > 1.5 s) |
| Big transitions | ≤ 1 per ~10 s, always on a spoken word |
| Loop | last frame flows into frame 0 |

## Layout (9:16)
| Zone | y range | Rule |
|---|---|---|
| Top safe | 0–260 | nothing readable |
| Title zone | 300–950 | big titles, numbers, the hero |
| Caption band | centre y 1150, bottom edge ≤ 1250 | captions only; art behind is dimmed (BandMask) |
| Floor | 1250–1920 | designed, never empty; nothing readable below 1440 |
| Right rail | x > 890 when y > 900 | nothing readable (both apps' buttons) |
| Edges | active element ≥ 140 px from every edge | measured on the exact beat frame |
| Hero size | hook beat: ≥ 40 % of frame height; other beats: ≥ 25 % of frame area | |

## Captions (style systems in `captions.md`)
| Item | Value |
|---|---|
| Default system | A "Ink line": Inter 800, 72 px (shrink to fit, min 56), sentence case |
| Hook system | C: 110–130 px, weight 900, ≤ 2 lines; the hook (0–3 s) plus at most one big-number line per short; steps down to A |
| Width | max 700 px, symmetric about x 540, one line |
| Page | 2–4 words, ≤ 20 chars, split by meaning, whole page shown from its first word |
| Page time | ≥ 0.45 s; hold through pauses < 0.7 s; hard cuts (≤ 3 f settle) |
| Active word | colour only (never weight, size, box or bounce) |
| Readable text elsewhere | ≥ 40 px; titles 110–160 px; contrast ≥ 7:1 |

## Motion (spec in `motion-craft.md`)
| Item | Value |
|---|---|
| Time grid | base unit 24 f (0.4 s); quantise durations to 6 f |
| Curves | `out` 0.22,1,0.36,1 · `snap` 0.16,1,0.3,1 · `in` 0.4,0,1,1 · `io` 0.65,0,0.35,1 · `whipIn` 0.7,0,0.84,0 · `step`; `linear` only for constant drift |
| Springs | presets only (`snappy` 816/46, `smooth` 247/27, `heavy` 130/23, `lively` 322/23); default `spring()` is banned (16 % overshoot) |
| Overshoot | text 0 % · chips ≤ 3 % · objects ≤ 7 % · rigid devices 0 % (lean 2–4° instead) |
| Keyframes | ≤ 4 per property per move; join moves with matching speed |
| Holds | hero ≥ 0.8 s after landing; 0.3 s of no new primary motion after a hit |
| Camera | 10–16 camera beats per short; push/pull 2–4 s on `io`; already moving after a cut |
| Depth | ≥ 3 depth layers per shot (4–6 planes with parallax) |
| Motion blur | only above ~30 px/frame |
| Stagger | causal (from the source) 1500–3000 px/s; lists 3–5 f/item, group ≤ 48 f, ≤ 6 items |

## Voice (details in `voice.md`)
| Item | Value |
|---|---|
| Model | `eleven_v4` (fallback `eleven_v3`); never Flash/Multilingual for tagged scripts |
| Settings | stability 0.45, similarity 0.80, `mp3_44100_192`, fixed `seed` per short |
| Takes | 1 full take per short; re-take only flagged lines, within 2 h of the take |
| Tags | 6–10 per 160 words, ≤ 1 mood change per sentence; CAPS on 1–2 words per script; ≤ 4 ellipses |
| Budget | ≈ 800–950 credits per full take, ≈ 1,200 per short incl. line fixes; hard cap 1,800 credits per short without the owner's OK |

## Audio (details in `sound.md`)
| Item | Value |
|---|---|
| Master | −14 LUFS ±0.5 integrated, ≤ −1.0 dBTP measured on the final MP4 (master WAV to TP −1.5) |
| Music under voice | median 18–22 dB below voice; 5th percentile ≥ 15 dB |
| SFX under voice | ≥ 10 dB below while voice speaks; ≥ 12 dB below and not rising at each line onset |
| SFX tail | nothing loud (within 10 dB of its peak) may reach the next voice line |
| Dead air | no gap ≥ 0.8 s below −50 dBFS except the one planned hole |
| Voice lines | each line within ±3 dB of the median line |
| LRA | 3–6 LU |

## Render and delivery
| Item | Value |
|---|---|
| Master | H.264, CRF ≤ 16, 1080×1920, 60 fps, AAC 48 kHz 320 kbps |
| Posting copy | < 100 MB (CRF 17 if needed) |
| Chat preview | files > 30 MB do not preview: send a light proxy or say "open it in the app" |
| Chunks | 60–150 frames per chunk, fresh process each, through the RAM guard |
| RAM guard | start only with ≥ 3 GB free; kill below 1.5 GB (16 GB machine) |
| Versions | `<slug>-vN.mp4`, never overwrite; keep `<slug>-vN-premaster.mov` for audio-only fixes |

## Posting (details in `posting-analytics.md`)
| Item | Value |
|---|---|
| Slots | per channel `posting.json` (Decoded: 06:30 and 19:30 IST) |
| Stock | keep ≥ 2 approved shorts queued |
| Instagram | Reel, share to feed, AI label ON (`isAiGenerated: true`), no `firstComment` |
| YouTube | Short, category from `posting.json`, public, not made for kids; AI label only for realistic AI people/footage |
| Credits line | "voice: elevenlabs.io" in the title only while on the free plan |

## Review
| Item | Value |
|---|---|
| Critic | one Opus pass per stage (style frames, v1); fix A/B items; no numeric loop |
| Shot grade | 12-item checklist, pass = every item ≥ 7 and mean ≥ 8; any item ≤ 4 = rebuild |
