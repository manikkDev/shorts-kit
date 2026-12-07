# 05 - Voice, SFX, music and mix (for an agent that cannot hear)

Researched 2026-12-07. Nothing was installed or downloaded, no ElevenLabs credits were spent and no key was read.
This file builds on `D:\Adobe Pr Exports\Ai Edits\channel-system\decoded\research\04-voice.md` (2026-12-05). It
does not repeat the tag palette, beat map or script template from that file. Read 04 for those and this file for
everything after the script.

Labels: **[DOC]** official docs or terms page. **[MEAS]** measured by us on our own files today.
**[OURS]** our rule or recommendation. **[UNVERIFIED]** found only in third-party pages or not testable without
spending money. Check it before you rely on it.

---

## 0. Short answer

1. **Voice default:** `eleven_v4`, Declan Sage `kqVT88a5QfII1HNAEPTJ`, stability 0.45, similarity_boost 0.80,
   `output_format=mp3_44100_192` (the best format on Creator), a fixed `seed` per short. Get it through the
   **direct API `/with-timestamps` endpoint**, so you have the request-id for line fixes and exact word times.
2. **Cheap drafting path:** first the free `voice_qa.py pre` check, then `words_ts.py estimate` (timing with no
   audio). Use local Kokoro only to hear how the script flows, never for anything posted. Then **one** v4 take.
   Do not draft on Flash v2.5 or Multilingual v2, because they read tags out loud. [OURS]
3. **Fix only flagged lines**, within **2 hours** of the take: send `previous_request_ids`/`next_request_ids` and
   the same seed. Splice in silence with 5 ms fades (`voice_edit.py`), match the line's loudness, then re-run
   `voice_qa post`.
4. **Word times:** the ElevenLabs alignment gives exact times for the **text you sent**. It cannot catch skipped,
   extra or misread words, so the Whisper transcript plus `voice_qa post` stays the QA gate.
5. **Creator plan ($22, 121k credits):** paid-plan audio is commercial, except Beta Services. Unused credits roll
   over for up to 2 months. About 1,350 credits per short covers ~60 shorts a month with ~40k credits to spare.
6. **SFX:** keep our CC0 kit (103 files) as the source and add a **house palette** (§2.5) built from the sounds the
   owner already approved. Every cue must pass the **tail check** (time to peak and loud-tail end) and the
   **next-line check** (§2.4). The "bay hit" fails both: it peaks at 1.95 s and stays loud to 3.95 s. [MEAS]
7. **Repos:** earshot is **SAFE, USE (limited)**: as model-free `measure` and opt-in "ears", pinned to a commit,
   after the owner OKs the install. sfxwright is **SAFE, SKIP install**; borrow three ideas from it (§2.2).
8. **Music:** dark/techy ambient, no vocals, 70-100 BPM or no clear beat. Sources in order: Pixabay (Content ID
   flag off + licence PDF saved), Mixkit, then ElevenLabs Music `music_v2_5` (Creator allows online commercial
   use, no attribution). YouTube Audio Library is out, because we cross-post to Instagram.
9. **Mix:** voice > SFX > music. Music sits 18-22 dB under the voice during speech (5th percentile must be at least
   15 dB). No SFX within 10 dB of the voice while it speaks. One soft hit per short, placed in a voice gap.
10. **Master:** -14 LUFS integrated with two-pass loudnorm at TP -1.5 on the WAV. **Measure the MP4**: it must read
    -14 ±0.5 LUFS and a true peak of -1.0 dBTP or lower. Face ID v2 measured -0.9 dBTP, a small fail. [MEAS]

---

## 1. Voice (ElevenLabs)

### 1.1 Models today [DOC: docs/models, pricing/api, fetched 2026-12-07]

| Model | Use for us | Tags | Max chars | API price | Notes |
|---|---|---|---|---|---|
| `eleven_v4` | **Final narration** | yes | 100,000 | $0.08/1k chars (1 credit/char) | Flagship. Request stitching works. `clone_strength` applies only to PVCs. |
| `eleven_v4_turbo` | Tag experiments at half price | yes | n/s | 0.5 credit/char (04) | Real-time model. "May sound different" from v4, so never mix it into a final take. |
| `eleven_v3` | Backup only | yes | 5,000 | $0.08/1k | No request stitching. |
| `eleven_multilingual_v2` | Fallback if v4 fails on one line | **no** (read aloud) | 10,000 | $0.08/1k | Has `speed`, `style` and `<break>`. |
| `eleven_flash_v2_5` | Not for narration | no | 40,000 | $0.04/1k | `eleven_turbo_v2_5` is deprecated; Flash replaces it. |
| `eleven_text_to_sound_v3` | Fill gaps in the SFX palette | - | - | $0.12/min of audio | v2 is the default but is **removed 1 Mar 2027**. Always pass `model_id` v3. |
| `music_v2_5` | Custom beds | - | - | $0.15/min | `music_v1` is **removed 31 Jan 2027**. |
| `eleven_multilingual_sts_v2` / `eleven_english_sts_v2` | Speech to Speech (voice changer) | - | - | $0.12/min | §1.7 |

### 1.2 Default request (final take) [DOC fields, OURS values]

```text
POST https://api.elevenlabs.io/v1/text-to-speech/kqVT88a5QfII1HNAEPTJ/with-timestamps?output_format=mp3_44100_192
header: xi-api-key: <from env ELEVENLABS_API_KEY; never printed>
{
  "text": "<script.voice.txt joined with \n>",
  "model_id": "eleven_v4",
  "language_code": "en",
  "voice_settings": {"stability": 0.45, "similarity_boost": 0.80},
  "seed": 20261208,                      // yyyymmdd of the short; best-effort repeatability only
  "apply_text_normalization": "auto"     // we already write numbers as words; auto is a safety net
}
```

- On v4, do not send `style`, `speed` or `use_speaker_boost`. 04 found that v4 ignores them. Pace comes from tags,
  punctuation and line breaks.
- `mp3_44100_192` needs Creator or above. 44.1 kHz PCM/WAV needs **Pro**. Convert to 48 kHz WAV once and edit that
  copy. Never re-encode the mp3 in steps. [DOC]
- Our MCP connector (`creative_generate_speech`) has no seed, no stitching and no timestamps. Keep it for tests.
  Use the API for finals, because the cost per take is the same and you get the request-id and alignment. [OURS]
- Save these files per take: `takeN.mp3`, `takeN.request-id.txt`, `takeN.el-words.json`, `takeN.settings.json`.

Minimal API script (stdlib only, untested because a call would spend credits; the word grouping below is tested):

```python
# tools/el_tts.py  usage: python -I el_tts.py <script.voice.txt> <out_prefix> [--prev ID ...] [--next ID ...]
import base64, json, os, sys, urllib.request
VOICE, MODEL = "kqVT88a5QfII1HNAEPTJ", "eleven_v4"
def tts(text, seed, prev=(), nxt=()):
    body = {"text": text, "model_id": MODEL, "language_code": "en", "seed": seed,
            "voice_settings": {"stability": 0.45, "similarity_boost": 0.80}}
    if prev: body["previous_request_ids"] = list(prev)[-3:]   # max 3, newest last, < 2 h old
    if nxt: body["next_request_ids"] = list(nxt)[:3]
    req = urllib.request.Request(
        f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}/with-timestamps?output_format=mp3_44100_192",
        data=json.dumps(body).encode(), method="POST",
        headers={"xi-api-key": os.environ["ELEVENLABS_API_KEY"], "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=300) as r:
        rid, js = r.headers.get("request-id"), json.load(r)
    return base64.b64decode(js["audio_base64"]), rid, js.get("alignment")

def words_from_alignment(al):
    """ElevenLabs character alignment -> [[word, start, end]]; anything inside [..] (audio tags) is dropped."""
    out, cur, s, e, depth = [], "", None, None, 0
    for ch, t0, t1 in zip(al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]):
        if ch == "[": depth += 1; continue
        if ch == "]": depth = max(0, depth - 1); continue
        if depth or ch.isspace():
            if cur: out.append([cur, round(s, 3), round(e, 3)]); cur = ""
            continue
        if not cur: s = t0
        cur, e = cur + ch, t1
    if cur: out.append([cur, round(s, 3), round(e, 3)])
    return out
```
The output feeds straight into `voice_edit.py` and `words_ts.py align` (format `{"words": [[w, s, e], ...]}`).
How tags appear in v4's `alignment` is not documented. The function drops bracketed text either way, and
`words_ts.py align` asserts that the words match the script, so a mismatch fails loudly. [UNVERIFIED until the
first paid take]

### 1.3 Timestamps vs transcription [DOC + OURS]

| Need | Tool | Why |
|---|---|---|
| Caption and cue times | ElevenLabs `alignment` (free with the take) | Character-exact, no Whisper mishearing of "13,560,000". |
| Was every word actually said? Tag read aloud? Extra words? | `tools/transcribe.py` (Whisper, free, local) + `voice_qa.py post` | The alignment is forced onto the input text, so it **cannot** show a skipped or hallucinated word. |
| Whisper and alignment disagree by more than 0.15 s on a word | Listen flag | Often a swallowed word or a tag artefact. |

Transcription stays in the gate. The alignment replaces only the timing source.

### 1.4 Regenerate only flagged lines and splice cleanly [DOC stitching, OURS steps]

1. Run `voice_qa post` **straight after** the take. Request-ids older than 2 hours cannot be used for stitching.
2. For each RETAKE line: send `text` = that sentence only, `previous_request_ids` = [take id], the same seed and
   settings. If the 2 h window is gone, use `previous_text` / `next_text`, which take plain neighbour sentences.
   [UNVERIFIED: whether context text is billed. Check `account_get_usage` before and after the first fix.]
3. Cut points come from `voice_qa`'s silence list. Both ends of the old line must sit in a silence of at least
   0.15 s. Use `voice_edit.py` with a remove range, then an insert: 5 ms fades at every join, and the word times
   move with the edit.
4. Before you insert, gain-match the new line. Its RMS over voiced frames must sit within ±1 dB of the median of
   the 2 lines either side. (voice_qa flagged a +4.9 dB line on the card take, so this happens.) [MEAS]
5. Check the sample rate and channels: same `output_format`, decoded to 48 kHz mono.
6. Re-run `voice_qa post` on the spliced WAV until RETAKE = 0. Then the owner hears the voice alone, with the
   LISTEN times.
7. Never mix models or seeds inside one short. If v4 fails the same line twice, rewrite the sentence (shorter,
   different first word) before you spend a third take. [OURS]

### 1.5 Text normalisation and pronunciation [DOC]

- `apply_text_normalization`: `auto` (default), `on` or `off`. We write numbers, units and symbols as words
  (`voice_qa pre` fails on digits), so `auto` rarely acts. Leave it on.
- Pronunciation dictionaries: up to 3 per request via `pronunciation_dictionary_locators` (id + optional version).
  Phoneme rules work on v4. Alias rules work on every model. Matching is case-sensitive. Make **one** channel
  dictionary (aliases: "Nvidia", "NVIDIA", "SQL", "GIF", "Qualcomm" and so on) and send it on every request. It
  costs nothing per use.

### 1.6 Plan facts, licence, attribution [DOC, fetched 2026-12-07]

- Creator: $22/month ($11 the first month), **121k credits**, mp3 at 128 and 192 kbps, 5 concurrent requests.
  Unused credits **roll over for up to two months**, capped at 2x the quota. Rollover ends if you downgrade or cancel.
- "All paid plans include a commercial license, **provided you're not using Beta Services**." Before a final take,
  check that the model picker shows no alpha/beta/preview label on v4, SFX v3 or Music v2.5.
- Free plan: no commercial use, and the title must contain "elevenlabs.io" or "11.ai" ("Eleven Music" for music).
  Free-plan audio stays non-commercial **after** an upgrade. Content made during a paid subscription stays usable
  commercially after you cancel.
- Declan is a **Voice Library** voice. If the owner stops sharing it, the notice period (30 days to 2 years) keeps
  it usable for us until that period ends. Record Declan's notice period from the voice card in
  `channel-system/decoded/VOICE.md`, and keep a backup voice tested once. [DOC]
- Purely AI-generated audio has weak copyright protection (US Copyright Office, Jan 2025, as summarised in
  sfxwright's rights notes). That is fine for us. It also means nobody can Content-ID our voice.

### 1.7 Speech to Speech, voice design: when [OURS]

- **Speech to Speech** (voice changer, $0.12/min API): the owner records one stubborn line with the wanted rhythm,
  and STS converts it to Declan. Use it only when a line fails twice on v4 **and** rewriting did not help. It needs
  a quiet room and a decent mic. The credit price on Creator is [UNVERIFIED]; read it in the UI first.
- **Voice design** (`eleven_ttv_v3`): only for a second channel's narrator. Never use it to "fix" Declan.

---

## 2. SFX

### 2.1 Sources and licence verdicts

| Source | Licence (as read 2026-12-07) | Verdict for a monetised YT + IG channel |
|---|---|---|
| **Our kit** `.claude/skills/sound-effects/sfx/` | 103 files, all CC0 1.0 (Kenney + Freesound CC0) [MEAS manifest] | **Default.** Bundled previews are trimmed OGGs; fetch the original for hero sounds. |
| **Freesound API** | Per file: CC0 / BY / BY-NC. Filter `license:"Creative Commons 0"`. Search with a token; **download of the original needs OAuth2**. Previews are lossy (hq-mp3 ~128k, hq-ogg ~192k). A `gen_ai_preference` field exists. [DOC] | **Use CC0 only.** BY only with a credit line in the description. Never NC. Do not ship API previews. |
| **Openverse API** `api.openverse.org/v1/audio/?q=..&license=cc0&source=freesound` | Anonymous search works. Sources: freesound (592k), jamendo, wikimedia_audio. Results carry `license`, `creator`, `foreign_landing_url`, `attribution`, duration in ms; `url` is the Freesound **preview** mp3. [MEAS: 240 CC0 "whoosh" hits] | **Use as a discovery index.** Fetch the original from the landing page; the owner downloads it in a browser. |
| **ElevenLabs Sound Effects** `eleven_text_to_sound_v3` | Paid plan = commercial. `duration_seconds` 0.5-30, `prompt_influence` 0-1 (default 0.3), `loop`. [DOC] Older help-centre rates: ~40 credits/s (web, manual duration) or 200 credits for an auto web generation of 4 variants [UNVERIFIED, page now points to pricing] | **Use to fill palette gaps**, once per sound, then the sound lives in the palette. |
| Pixabay SFX | Free, no credit, commercial OK; no standalone redistribution [DOC] | OK; owner downloads in a browser. |
| Mixkit SFX | Free licence: video use OK, no redistribution, never bundle [kit SKILL.md] | OK at runtime only. |
| Sonniss GDC bundles (2015-2026) | Earlier years: royalty-free, commercial, no attribution, no AI training, no redistribution. 2026 text not read. [UNVERIFIED for 2026] | **Best upgrade path for hero sounds** (impacts, whooshes in WAV). The 2026 bundle is ~7.5 GB, so ask the owner before any download. |
| BBC Sound Effects (RemArc) | Personal, educational, research only; commercial use needs a Pro Sound Effects licence. Monetised or sponsored use counts as commercial. [3rd-party quotes of BBC text] | **Skip.** |

### 2.2 Repo audits (read through `gh api`, nothing cloned or run)

**earshot** (github.com/Leonxlnx/earshot): MIT, Python, v1.0.0 released 2026-11-20, last push 2026-11-22, created
2026-10-15, ~6.6k stars, 500 forks.
- What it is: 922 procedurally rendered SFX designs (309 "learned" from 692 public-domain recordings; it ships the
  numbers, not the audio), plus model-free `measure` (LUFS, true peak, LRA, envelope, spectrum) and optional
  "listen" tools (`describe`, `match`, `critique`). Those use CLAP `laion/larger_clap_general` and an AudioSet AST
  tagger.
- Network: the base install downloads no model. The `listen` extra downloads ~1.1 GB (2.2 GB on disk) from the
  Hugging Face Hub on first use. `EARSHOT_OFFLINE=1` blocks that. The `llm` critique uploads audio to Gemini only
  when `GEMINI_API_KEY` is set **and** `--yes-upload` / consent=true is passed. The key goes in a header and is
  never logged (`earshot/llm.py`). No telemetry found: grep for requests/urllib/socket/posthog/sentry found only
  ffmpeg/ffprobe subprocesses, HF model ids and the Gemini module.
- Install traps: **the PyPI name `earshot` belongs to another project**. Install only
  `pip install "earshot[measure] @ git+https://github.com/Leonxlnx/earshot@<commit>"` into its own venv. The Claude
  plugin registers an MCP server (`earshot mcp`). Very young and very fast-growing, so pin a commit.
- **Verdict: SAFE. USE (limited), after the owner OKs the install.** Use `earshot measure` for envelopes and
  loudness of candidates, and optionally `match FILE "short soft low thump"` as a second, non-human opinion. Do not
  use its synthesized sounds for hero moments, because the owner already called code-made SFX cheap. Its own docs
  say the newer sets are "measured but not yet judged by anyone".

**sfxwright** (github.com/m4bwav/sfxwright): MIT, standard library only, created 2026-11-07, last push 2026-12-07,
7 stars, one maintainer.
- Network: `urllib` only to a **local** ComfyUI (`127.0.0.1:8188/8199`, or `SFX_COMFY_URLS`/`COMFYUI_URL`).
  Subprocess only for ffmpeg and an optional sibling `mw.py`. No hooks, no MCP and no telemetry in
  `plugin.json`. It only checks whether `ELEVENLABS_API_KEY` exists (as a boolean) and never reads the value out.
- Content: a synth set, `check` (clipping, DC, cut ends, clicks, padding, loop seam), `avsync` (lag in ms against
  picture motion), `set`/`timing` (near-duplicates, machine-gun repeats), and `ship` (licence provenance:
  BLOCKED/CHECK/CLEAR). Its README says the checks were tested on a small set, and that "clicks under a loud sound
  and low noise often are not" caught.
- Red flag (scope, not security): the skill points to a family of sibling plugins (musicwright, voicewright,
  cinewright, grindwright, everscout). Installing it pulls the agent toward a whole ecosystem.
- **Verdict: SAFE. SKIP the install.** Borrow three ideas: (1) a `sounds.json` cue list with provenance per file
  (source, licence, edits), (2) an A/V sync check in ms, (3) a "ship" gate that blocks unknown licences.

### 2.3 What made our SFX feel cheap (from 02-owner-feedback + this research) [OURS]

Signs of a cheap sound pass, as the owner flagged them:
- A sound on every cut.
- The same pack in every video.
- Literal UI sounds on emotional lines (the Face ID unlock chime).
- Code-made beeps.
- A swelling impact landing on the next line.

What the earshot motion-SFX notes (secondary) add:
- Clicks of 10-80 ms; trim cues shorter than they feel in isolation.
- UI swipes of 100-250 ms with no low end.
- Hovers either silent or 12-20 dB under a click.
- A riser ends on the hit and is then cut or ducked 3-6 dB.
- Round-robin jitter of ±0.3-1 semitone and ±1-2 dB, and never the same sample twice in a row.

### 2.4 The SFX method (every short)

1. **Sound list from the shot list.** Write a `sounds.json` next to the mix script, or have `put()` append to it.
   Each entry is `{word, nth, offset, role, file, db, len, why}`. `role` is one of: `ui`, `whoosh`, `hit`,
   `riser`, `bed`, `texture`. Budget: **at most 1 cue per 1.5 s on average** (~25-35 per short), **exactly one
   `hit`** at the reveal, no cue under the last line or payoff unless planned (X1), and no sound on a cut that has
   no motion.
2. **Sync points** come from the same `words.ts` the video uses (the existing `s("word", n)` pattern):
   - `ui` and `hit`: on the frame (±1 frame = ±16.7 ms at 60 fps). Use peak alignment (`align: "peak"` in
     `sfx_stem.py`) for files with a pre-roll.
   - `whoosh`: starts 2 frames before the move, with its peak at the fastest point of the move.
   - `riser`: **ends** on the hit. Cut it with `len` and a 30 ms fade.
3. **Tail check per cue (the "no swell" rule).** Measure the file's RMS in 50 ms windows. It must pass both:
   - `time_to_peak` is 0.25 s or less for `hit`/`ui`/`whoosh`. A riser's peak must sit within 50 ms of its cut point.
   - `loud_end` (the last window within 20 dB of the peak) must be at least **0.15 s before the next voice onset**.
     If not, cut it with `len`, swap the file, or move it into a longer gap.

   Measured today [MEAS]:

   | File | time_to_peak | loud_end | Verdict |
   |---|---|---|---|
   | `impact/fs-347561-micheal-bay-hit.ogg` | 1.95 s | 3.95 s | **FAIL**, banned |
   | `impact/kenney-sci-lowfrequency-explosion-000.ogg` | 0.20 s | 0.85 s | OK in a gap of 1.0 s or more |
   | same file cut to 0.7 s | 0.20 s | 0.70 s | OK, the approved hit |
   | `riser/fs-685256-...short` | 2.0 s of 2.46 s | 2.25 s | riser: cut at the hit |

4. **Overlap check on stems** (`mix_qa`, §4.4):
   - No SFX within 10 dB of the voice while it speaks.
   - At every line onset, the SFX level must be 12 dB or more under the voice and **not rising** compared with
     the 0.5 s before. This catches a swell even when the file passed step 3 in isolation.
5. **A/V sync check:**
   - Run `librosa.onset.onset_detect(y=sfx_stem, sr=48000, units="time", backtrack=True)` and match each
     `sounds.json` time within ±17 ms. Report the misses.
   - On the final MP4: the audio `start_time` must be 0 and the audio duration within 1 AAC frame (21 ms) of the
     video. Check with `ffprobe -v error -show_entries stream=codec_type,start_time,duration -of csv=p=0 out.mp4`.
6. **Ducking:** SFX are not ducked; they are placed in gaps or kept low. Music is ducked (§3.3). Room tone sits at
   -32 to -35 dB and is cut 0.12 s around hits, as `sfx_stem.py` `duck` does now.
7. **Prove it:** per cue, a waveform PNG (voice + SFX, ±1 s) and the 5 riskiest timestamps for the owner's
   headphones. These are the hit, any riser, any SFX inside speech, and the first and last cue.

```python
import numpy as np
def tail_check(y, sr, win=0.05):
    """(time to the loudest 50 ms, end of the part within 20 dB of it) in seconds. Tested on the files above."""
    h = int(win * sr); n = len(y) // h
    d = 20 * np.log10(np.sqrt((y[: n * h].reshape(n, h) ** 2).mean(1)) + 1e-9)
    pk = int(np.argmax(d)); loud = np.nonzero(d > d[pk] - 20)[0]
    return pk * win, (loud[-1] + 1) * win
```

### 2.5 House palette for Swertz Decoded [OURS, from files in the two owner-approved mixes]

Store it as `channel-system/decoded/sfx-palette.json`: role, file, gain range, max length, measured tail and an
approval note. The agent picks from the palette first, then from the kit, then generates. Starting set (all in the
CC0 kit and all used in the approved Face ID v2 / bank card v2):

| Role | Files (kit-relative) | Gain vs mix | Max len |
|---|---|---|---|
| hit (1 per short) | `impact/kenney-sci-lowfrequency-explosion-000.ogg` (cut) + `impact/kenney-impact-impactsoft-heavy-000.ogg` under it | -16 / -21 dB | 0.7 s |
| soft accent | `kit/pop.ogg`, `pop/kenney-interface-maximize-001.ogg` | -16 to -22 | 0.4 s |
| ui | `click/kenney-interface-click-001.ogg`, `click/kenney-interface-toggle-001.ogg`, `tick/fs384187.ogg`, `ui-blip/kenney-digital-pepsound1..3.ogg`, `ui-blip/kenney-digital-twotone1.ogg` | -12 to -25 | 0.3 s |
| whoosh / move | `kit/whoosh.ogg`, `whoosh/fs-169867-swoosh.ogg`, `whoosh/fs-683101-quick-woosh.ogg`, `transition/fs-786514-swoosh-v2.ogg`, `transition/fs-702773-swipe-wav.ogg`, `transition/fs-850347-swipe-various.ogg`, `transition/kenney-interface-scroll-001.ogg` | -15 to -24 | 1.3 s |
| shimmer / scan | `ding/kenney-interface-glass-002.ogg`, `riser/kenney-digital-phaserup1.ogg`, `riser/kenney-digital-phaserup3.ogg`, `riser/kenney-digital-powerup2.ogg` | -15 to -24 | 1.2 s |
| riser (ends on hit) | `riser/fs-685256-riser-sound-effect-short-wav.ogg` | -20 | 0.9 s |
| error / data | `glitch/kenney-interface-glitch-002.ogg`, `typing/fs-511418-data-reveal-sound.ogg` | -19 to -22 | 0.8 s |
| bed | `ambience/fs-329533-room-tone-in-an-apartment-livi.ogg` | -32 | loop |
| **banned** | `impact/fs-347561-micheal-bay-hit.ogg`; any chime under the payoff; sine beeps made in code | - | - |

Each short must use 3 or more palette files the last short did not use, for variety (X3 and the YouTube "repetitive
content" risk). Upgrade path: replace the hit and the whooshes with Sonniss WAV originals once the owner downloads
the bundle. Run the tail check on every replacement.

---

## 3. Music

### 3.1 Sources (shorts posted to YouTube **and** Instagram)

| Source | Terms that matter | Content ID risk | Verdict |
|---|---|---|---|
| **Pixabay Music** | Free, commercial, no credit needed; no standalone redistribution [DOC licence summary] | Some tracks are registered by their artists, and Pixabay cannot clear them with YouTube. A claim is disputed with the track's licence (3rd-party copy of Pixabay's steps). YouTube **blocks Shorts longer than 1 minute that have an active claim**. [DOC YouTube via search] | **Default** (used in both approved shorts). Only take tracks with the "Content ID registered" mark off. Save the licence PDF in `assets-licence.md`. Keep shorts at 60 s or less. |
| **Mixkit Music** | Free licence: YouTube and social OK; registering with Content ID is forbidden | Low | Good second source. |
| **ElevenLabs Music** `music_v2_5` (Creator) | Creator: "All online and offline commercial use permitted, except film, TV, radio, and Studio Games", no attribution, "For Individual Use Only", 62 generation minutes/month; AI-disclosure duty where a platform asks [DOC music-terms] | Very low (no third-party owner) | **Use for a custom bed** when stock does not fit. Test once; the credit price per minute is [UNVERIFIED], so read it in the UI. |
| YouTube Audio Library | Made for YouTube videos; off-platform use is unclear; CC tracks need a credit | Low on YouTube | **Skip**, because we cross-post to Instagram. |
| Free Music Archive / Jamendo (via Openverse) | Per track CC; many are NC | Mixed | Only CC0 or CC-BY with a credit. Last resort. |

### 3.2 Picking by mood and BPM (measured, because the agent cannot hear)

- Owner taste: dark, techy ambient (approved: "Ambient Technology IDM", "Sound of Magnet (Dark Atmosphere)").
  Never bright, playful or "curious". "Curious Mind" was rejected as "Cocomelon". [02-owner-feedback]
- Filters before the owner hears anything: no vocals (title, tags and `earshot describe` if installed); length of
  at least the short + 10 s, for the offset search; `librosa.beat.beat_track` tempo 70-100 BPM or a weak beat;
  median spectral centroid **under ~2.5 kHz** (dark); **1-4 kHz band at least 6 dB under the 100-500 Hz band**,
  which leaves room for the voice; LRA 6 LU or less. [OURS thresholds, tune after 3 shorts]
- Give the owner **3 links with one marked**, then download only after their pick (memory: music-pending, U1).

### 3.3 Editing music to the voice [OURS, pattern from `mix_card.py`]

- **Offset search:** pick the music start so its strongest onset (in `onset_strength`) lands on the reveal word.
  This exists already in `mix_card.py`. Also snap the music start to a beat from the corrected beat grid
  (`sound-effects` skill step 3). That way the fade-in does not start mid-bar.
- **Duck envelope** (offline, so it can look ahead):
  - Voice activity = RMS above -40 dBFS in 20 ms hops, dilated by 0.3 s.
  - Music sits at **-18 to -22 dB below the voice** during speech and rises **6-9 dB in gaps of 0.6 s or more**.
  - Attack 0.1-0.2 s *before* the voice onset (lookahead), release 0.4-0.6 s.
  - The current code uses an attack coefficient of 0.22 and a release of 0.04 per 20 ms hop, about a 0.1 s attack
    and a 0.5 s release. Keep it.
- **Near-silent beat** before the reveal: music gain 0.08 (-22 dB) for 0.25-0.5 s, then the accent. This exists
  already as `hole`.
- **Ends:** fade in over 0.6 s. Then either end on a downbeat at `VOICE_END + 0.45` or fade out over 1.2 s. Never
  cut mid-note without a fade.
- If you use ElevenLabs Music: send a `composition_plan` (`music_v2_5`) whose chunk `duration_ms` values follow the
  beat map (hook / setup / build / twist / payoff, each chunk 3,000 ms or more). Put "no vocals, sparse, dark
  ambient electronic, no lead melody" in `positive_styles` and "vocals, bright, playful, ukulele, whistling" in
  `negative_styles`, with `output_format` mp3_48000_192. The style words are our guess; test once.
  `force_instrumental` works only with `prompt`, not with a plan. [DOC fields]

---

## 4. Mix and master

### 4.1 Targets [OURS from DOC-ish consensus + MEAS]

| Item | Target | Check on |
|---|---|---|
| Integrated loudness | **-14 LUFS ±0.5** | final MP4 |
| True peak | **≤ -1.0 dBTP** on the MP4 (master the WAV to -1.5, because AAC adds ~0.5 dB) | final MP4 |
| LRA | 3-6 LU (our approved masters: 3.1 and 3.4) [MEAS] | final MP4 |
| Voice-to-music during speech | 5th percentile **≥ 15 dB**, median 18-22 dB | stems |
| SFX vs voice during speech | always **≥ 10 dB** under | stems |
| SFX at each line onset | ≥ 12 dB under and not rising | stems |
| Voice line loudness spread | each line within ±3 dB of the median line | voice (voice_qa) |
| Dead air | no gap of 0.8 s or more below -50 dBFS on the whole mix, except the planned hole | mix |
| Voice start | speech at 0.2 s or earlier | voice (voice_qa) |
| Mono fold-down | mono loudness within 1.5 LU of stereo | final MP4 |
| Clipping / DC | 0 samples at full scale; DC offset under 0.1 % | mix WAV |

Platform notes:
- YouTube turns loud audio down to its reference (commonly cited as -14 LUFS) and does not turn quiet audio up.
- Meta publishes no loudness target for Reels. Vendor tables disagree (-14 vs -10/-12). One -14 master for both is
  the working choice. Only secondary sources were found for this.

Measured today [MEAS]:
- Bank card v2 MP4: -14.1 LUFS, -1.4 dBTP. OK.
- Face ID v2 MP4: -14.1 LUFS, **-0.9 dBTP**. Slightly over.
- The bank card premaster WAV was -19.7 LUFS at a -3.0 dBFS sample peak, so the master adds about 5.6 dB.

### 4.2 Voice chain (apply a step only if its measurement says so) [OURS values, ffmpeg 9.0.2 option names]

ElevenLabs output is already clean and compressed. Process lightly, and justify each step with a before/after number.

```bash
ffmpeg -i voice-fixed.wav -af "highpass=f=70,\
equalizer=f=220:t=q:w=1.0:g=-2,\
equalizer=f=3200:t=q:w=1.2:g=1.5,\
deesser=i=0.25:m=0.5:f=0.5,\
acompressor=threshold=0.1:ratio=2.5:attack=8:release=150:knee=2.8:makeup=1.4,\
aresample=48000" -c:a pcm_s24le voice-proc.wav
# threshold 0.1 = -20 dBFS; makeup 1.4 = +3 dB. Linear values, because these filters take amplitude, not dB.
```

| Step | Apply if (measure first) | Verify after |
|---|---|---|
| highpass 70 Hz | energy below 70 Hz is within 30 dB of the 100-300 Hz band | sub band drops; speech LUFS changes by less than 0.3 LU |
| -2 dB at 220 Hz | 150-300 Hz band is more than 4 dB above 1-4 kHz (Declan is deep and husky) | ratio down ~2 dB |
| +1.5 dB at 3.2 kHz | 2-5 kHz is more than 8 dB under 150-300 Hz | ratio up; no new peaks |
| deesser | per-line 5-9 kHz energy more than 4 dB above the line median | flagged lines within 2 dB |
| compressor | crest factor over 18 dB, or the line loudness spread is wide | crest down 2-4 dB; line spread under ±3 dB |

### 4.3 Master: two-pass loudnorm, then measure the MP4

```bash
# pass 1: measure
ffmpeg -hide_banner -i mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=7:print_format=json -f null - 2>&1 | tail -12
# pass 2: copy measured_* from pass 1; linear=true. Check that the JSON says "normalization_type": "linear".
# If it fell back to "dynamic" (pumping), put alimiter=limit=0.79 (-2 dBFS) in front of loudnorm and redo pass 1.
ffmpeg -i mix.wav -af "loudnorm=I=-14:TP=-1.5:LRA=7:measured_I=<i>:measured_TP=<tp>:measured_LRA=<lra>:\
measured_thresh=<th>:offset=<off>:linear=true:print_format=summary,aresample=48000" -c:a pcm_s24le master.wav
# loudnorm upsamples internally (192 kHz), so aresample back to 48 kHz.
# mux: video stream copy + AAC 320k, then MEASURE THE MP4:
ffmpeg -nostats -i final.mp4 -vn -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|LRA:|Peak:"
ffmpeg -nostats -i final.mp4 -vn -ac 1 -af ebur128=peak=true -f null - 2>&1 | grep -E "I:"   # mono fold-down
```
`ffmpeg-skill/scripts/loudness.py` does this already, but it fails under `python -I` (02-owner-feedback K1). Run it
without `-I`, or use the two raw commands above.

### 4.4 `mix_qa`: checks on stems (tested on synthetic stems today)

The mix scripts should write `voice.wav`, `sfx.wav` and `music.wav` (post-gain, pre-master) next to `mix-vN.wav`.
That is a 3-line change to the `mix_card.py` pattern. Then:

```python
import numpy as np
def db_frames(y, sr, win=0.4, hop=0.1):
    """RMS dBFS per 400 ms window, 100 ms hop (unweighted: fine for stem-vs-stem ratios; use ebur128 for absolutes)."""
    h, w = int(hop * sr), int(win * sr)
    c = np.concatenate([[0.0], np.cumsum(y.astype(np.float64) ** 2)])
    idx = np.arange(0, max(1, len(y) - w), h)
    return 10 * np.log10((c[idx + w] - c[idx]) / w + 1e-12), hop

def ranges(mask, hop):
    d = np.diff(np.concatenate([[0], mask.astype(int), [0]]))
    return [(a * hop, b * hop) for a, b in zip(np.nonzero(d == 1)[0], np.nonzero(d == -1)[0])]

def mix_qa(voice, sfx, music, sr, vmr_min=15.0, sfx_under=10.0, next_line=12.0, dead=0.8):
    v, hop = db_frames(voice, sr); s, _ = db_frames(sfx, sr); m, _ = db_frames(music, sr)
    n = min(len(v), len(s), len(m)); v, s, m = v[:n], s[:n], m[:n]
    act, out = v > -40, []
    vmr = (v - m)[act]
    if vmr.size and np.percentile(vmr, 5) < vmr_min:
        out.append(f"music too loud under voice: 5th pct {np.percentile(vmr, 5):.1f} dB (< {vmr_min})")
    out += [f"SFX within {sfx_under} dB of the voice {a:.1f}-{b:.1f}s" for a, b in ranges(act & (s > v - sfx_under), hop)]
    for i in [i for i in range(3, n) if act[i] and not act[i - 3:i].any()]:      # each line onset
        k = min(n, i + 5)
        if s[i:k].max() > v[i:k].max() - next_line or s[i:k].max() > s[max(0, i - 5):i].max() + 1:
            out.append(f"SFX loud or rising onto the line at {i * hop:.1f}s")     # the bay-hit rule
    mix = 10 * np.log10(10 ** (v / 10) + 10 ** (s / 10) + 10 ** (m / 10))
    out += [f"dead air {a:.1f}-{b:.1f}s" for a, b in ranges(mix < -50, hop) if b - a >= dead]
    return out   # empty list = pass
```
Self-test: a synthetic swell from 3.2 s to 5 s under a line that starts at 5 s gives "SFX loud or rising onto the
line at 4.7s". A clean stem set returns `[]`. Ship it as `tools/mix_qa.py` with that test as `__main__`.

### 4.5 Order of operations for the agent (audio part of a short)

1. Script OK'd by the owner, then run `voice_qa pre` (free; must show 0 errors).
2. One v4 take via the API (`/with-timestamps`). Save mp3, request-id, alignment and settings.
3. Transcribe, then `voice_qa post`. Fix RETAKE lines with stitching within 2 h. Do POST-FIX edits with `voice_edit.py`.
4. Owner hears the voice alone, with the LISTEN times. Get the "Voice OK".
5. `words_ts.py align`, then build the video. Write `sounds.json` from the shot list and the palette.
6. Tail check on every cue file. Offer 3 music picks, the owner picks one, then download it and record the licence.
7. Mix script, which writes the 3 stems + mix. Then `mix_qa` (must return `[]`) and the onset sync check (±17 ms).
8. Voice chain only where measured. Master with two-pass loudnorm. Mux, then measure the MP4 (-14 ±0.5,
   ≤ -1.0 dBTP, mono within 1.5 LU).
9. Send the owner 5 risky timestamps plus waveform PNGs. Never say "it sounds good".

---

## 5. Cost table (Creator, $22 / 121k credits; one credit ≈ $0.00018)

| Item | Credits | Per short | 60 shorts / month |
|---|---|---|---|
| v4 full take, 120-133 words + 6-10 tags ≈ 850-950 chars | 1 per char | ~900 | ~54k |
| Line fixes: ~2 lines × ~120 chars (stitched; context IDs not billed as text) | 1 per char | ~250 | ~15k |
| One hook re-take (stability 0.40) on 1 in 3 shorts | 1 per char | ~50 avg | ~3k |
| **Voice subtotal** | | **~1,200** | **~72k** |
| SFX generation to fill palette gaps (one-off, ~10 sounds × 2 s, then reused) | ~40/s web [UNVERIFIED] | - | ~1k once |
| Music bed via ElevenLabs Music (only when stock fails, ~1 in 5 shorts, 75 s) | n/s; 62 gen-min cap | - | read in UI |
| Kokoro drafts, Whisper, voice_qa, mix_qa, loudnorm | free (local) | 0 | 0 |
| v4 Turbo tag experiments (API, 0.5 credit/char) | 0.5 per char | - | ~2k |
| **Buffer** (rollover ≤ 2 months) | | | **~45k spare** |

Compare 04's "normal" figure of ~1,470 per short (1,060-char take). The 120-133 word budget makes the take shorter.
The connector's default of 2 takes per call doubles every number, so always set `generations_count: 1`.

---

## 6. Not verified / open

- How v4's `alignment` represents audio tags (handled defensively; check on the first paid take).
- Whether `previous_text`/`next_text` context is billed.
- Credits per second for SFX v3 and credits per minute for Music v2.5 on Creator.
- Whether v4 / SFX v3 / Music v2.5 carry any Beta label in the UI (a Beta label removes the commercial licence).
- The Sonniss 2026 licence text; Pixabay's own Content ID page (only a third-party copy was found); a Meta Reels
  loudness spec (none published).
- The `mix_qa` thresholds (15 / 10 / 12 dB) are first guesses. Tune them on the next 3 shorts against the owner's
  verdicts.

## Sources

ElevenLabs (official):
- Models: https://elevenlabs.io/docs/models
- Pricing: https://elevenlabs.io/pricing ; API pricing: https://elevenlabs.io/pricing/api
- TTS with timestamps: https://elevenlabs.io/docs/api-reference/text-to-speech/convert-with-timestamps
- Request stitching: https://elevenlabs.io/docs/eleven-api/guides/how-to/text-to-speech/request-stitching
- Pronunciation dictionaries: https://elevenlabs.io/docs/eleven-api/guides/how-to/text-to-speech/pronunciation-dictionaries
- Publishing / commercial / attribution: https://elevenlabs.io/docs/help-center/legal/can-i-publish-the-content-i-generate-on-the-platform
- Beta Services addendum: https://elevenlabs.io/bsa
- Voice Library notice period: https://elevenlabs.io/docs/help-center/product/voices/voice-library/what-is-a-notice-period
- Sound effects API: https://elevenlabs.io/docs/api-reference/text-to-sound-effects/convert
- SFX cost (help centre): https://elevenlabs.io/docs/help-center/product/core-capabilities/sound-effects/how-much-does-it-cost-to-generate-sound-effects
- Music compose API: https://elevenlabs.io/docs/api-reference/music/compose
- Music terms (Commercial Rights Table): https://elevenlabs.io/music-terms

SFX and music sources:
- earshot: https://github.com/Leonxlnx/earshot (README, `earshot/config.py`, `earshot/llm.py`, `.claude-plugin/plugin.json`,
  `docs/motion-sfx-techniques.md`)
- sfxwright: https://github.com/m4bwav/sfxwright (README, SECURITY.md, `skills/sfxwright/references/rights.md`,
  `skills/sfxwright/scripts/sfx.py`)
- Openverse API: https://api.openverse.org/v1/ (audio search and `/v1/audio/stats/`)
- Freesound API: https://freesound.org/docs/api/resources_apiv2.html
- Pixabay licence summary: https://pixabay.com/service/license-summary/
- Pixabay Content ID dispute steps (third-party copy): https://help.heygen.com/en/articles/8986144-content-id-claims-on-youtube
- YouTube Content ID claims: https://support.google.com/youtube/answer/6013276
- YouTube Audio Library: https://support.google.com/youtube/answer/3376882
- Mixkit licence: https://mixkit.co/license/
- Sonniss GDC bundle: https://sonniss.com/gameaudiogdc/ (2026 release: https://rekkerd.org/sonniss-releases-gdc-2026-game-audio-bundle/)
- BBC sound effects licence (press coverage): https://cdm.link/bbc-gives-away-16k-wav-sound-effects-disallows-using/

Loudness:
- ffmpeg filter options read locally: `ffmpeg -h filter=loudnorm|ebur128|acompressor|deesser|alimiter` (ffmpeg 9.0.2)
- Platform loudness tables (secondary, they disagree): https://www.forasoft.com/learn/audio-for-video/articles-audio/lufs-targets-per-platform-2026 ,
  https://openclip.app/learn/audio-normalization

Local files read: `tools/voice_qa.py`, `sfx_stem.py`, `voice_edit.py`, `tts_kokoro.py`, `words_ts.py`;
`videos/2026-12-08-bank-card-short/sound/mix_card.py`; `videos/2026-12-07-face-id-short/sound/mix_faceid.py`;
`.claude/skills/sound-effects/` (SKILL.md, MUSIC.md, manifest.json); memory notes `voice-gate-before-credits`,
`no-swelling-boom-hits`; `shorts-kit/research/02-owner-feedback-and-lessons.md`.
