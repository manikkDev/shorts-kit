# Sound: SFX, music, mix and master

Stages 4 (music options), 8 (SFX plan in PLAN.md) and 12 (mix, master, `mix_qa`) of `workflow.md`. Outputs:
`music-options.md`, the SFX rows of `PLAN.md`, `sound/mix_short.py` (cue table), `sound/voice.wav`, `sfx.wav`,
`music.wav`, `sounds.json`, `mix-vN.wav`, `master-vN.wav`, `export/<slug>-vN.mp4`.
Gates: **owner picks** the music from 3 links (and OKs the download); **owner reviews** the full mix in vN.
Every loudness, level and length number is in `house-numbers.md` (Audio, Format); this file links to it.
Evidence: `research/05-voice-sfx-music-mix.md` §2–§4, `research/02` §B8–B10, `research/01` §4.

The agent cannot hear. Audio is where past shorts slipped: a swelling boom landed on the next line, the SFX felt
"cheap", a music pick was "Cocomelon". So: measure every sound, place few of them, and give the owner timestamps.

## 1. The order (audio part of a short)

| # | Step | Tool | Gate |
|---|---|---|---|
| 1 | 3 music options with links, one marked "my pick" (with the script or the voice) | §6 filters | **owner picks**, OKs the download |
| 2 | SFX plan: one row per sound in PLAN.md, from the shot table | §2 | part of "Plan OK" |
| 3 | Tail check on every new file | `mix_qa.py tail` | PASS |
| 4 | Fill the CUES table in `sound/mix_short.py` (copied from the short template) | - | - |
| 5 | Run it: stems, mix, two-pass master, MP4, `mix_qa` | `mix_short.py` | `mix_qa` 0 FAIL |
| 6 | Send the owner the MP4 + 5 risky timestamps + what was measured | §11 | **owner reviews** |
| 7 | Sound-only change → new version by remux, no re-render | §10 | **"Approve"** of that file |

## 2. SFX method (every short)

**Fewer, designed sounds.** The owner's word for the old pass was "cheap": a sound on every cut, the same pack
in every short, literal UI sounds on emotional lines, code-made beeps, a boom that swelled onto the next line.

1. **Sound list from the shot table.** For each beat in PLAN.md ask: does the picture make a physical move or
   change here that a sound explains? If not, no sound. Write one row per sound: word, role, file, gain, length,
   why. The rows become the `CUES` table in `mix_short.py`; the script writes `sounds.json` with sync times and
   files (provenance per cue).
2. **Roles and budget** (proposed numbers, not yet in `house-numbers.md`):

   | Role | What | Budget |
   |---|---|---|
   | `ui` | taps, ticks, toggles on a visible UI event | trim to 10–80 ms of body; never on an emotional line |
   | `whoosh` | a fast move or camera push | starts ~2 frames before the move, peak at the fastest frame |
   | `hit` | the reveal | **exactly one** per short, short and soft, in a voice gap |
   | `riser` | builds into the hit | ENDS on the hit (cut with `len`, 30 ms fade) |
   | `accent`, `texture` | a soft pop, a shimmer, data | low; never a chime under the payoff |
   | `bed` | room tone | far below the voice, cut around the hit |

   At most about one cue per 1.5 s on average (`mix_qa` warns above it). No sound on a cut that has no motion.
3. **Sync points** come from the same `words.ts` the video reads: a cue's `ref` is a spoken word (`"wakes"`,
   `"so#2"`, `"slot+0.4"`). `ui` and `hit` land on the frame (±1 frame); files with a pre-roll get
   `{"align": "peak"}`.
4. **Tail check (the "no swell" rule)** on every file before it goes in the table:
   ```bash
   python -I "$SHORTS_KIT/tools/mix_qa.py" tail <file.ogg> --len 0.7 --role hit --gap 1.0
   ```
   `--gap` = seconds from the cue's start to the next voice line. A `hit`, `ui` or `whoosh` must peak within
   0.25 s of its start; a riser must peak at its cut; the loud part (within 20 dB of its peak) must end ≥ 0.15 s
   before the next line (`house-numbers.md`, Audio: SFX tail). The "bay hit" (`impact/fs-347561-…-bay-hit.ogg`)
   peaks at 1.95 s and stays loud to 3.95 s: **banned**. The approved hit is a low soft thump cut to 0.7 s.
5. **Next-line check** on the stems: `mix_qa stems` measures the SFX at every line onset (must be under the voice
   by the house margin and not swelling into it) and the whole SFX stem against the voice while it speaks.
6. **No SFX on the payoff line** unless the owner approved that exact sound (`{"approved": "owner OK <date>"}`
   in the cue's extras; set `PAYOFF` so `mix_qa` checks it). Emotional lines get silence or music only.
7. **Variation per short.** Use at least 3 palette files the last short did not use (compare its `sounds.json`),
   and never the same sample twice in a row; vary pitch ±0.3–1 semitone (`sfx_stem.py` `semi`) or level ±1–2 dB
   for repeats. Same pack every time = the "repetitive content" risk on YouTube and the owner's "cheap".
8. **Prove it:** `mix_qa` A/V sync (each `ui`/`hit`/`whoosh` onset within 17 ms of its cue) and the 5 risky
   timestamps for the owner: the hit, any riser, any SFX inside speech, the first and the last cue.

### The channel house palette
Each channel keeps `sfx-palette.json` at its root: the sounds the owner already approved, by role, with gain range,
max length, measured tail and an approval note. Pick from the palette first, then the kit, then generate.

```json
{"hit": [{"file": "kit:impact/<low-soft-thump>.ogg", "db": [-18, -15], "len": 0.7, "ttp": 0.20, "loud_end": 0.70,
          "ok": "bank card v2, 2026-12-08"}],
 "banned": [{"file": "kit:impact/fs-347561-…-bay-hit.ogg", "why": "swells onto the next line"}]}
```
Example: Swertz Decoded's starting palette is the set used in the approved Face ID v2 and bank card v2
(research/05 §2.5): one soft low hit, soft pops, interface clicks and blips, swooshes, glass shimmer, one short
riser, a data texture, room tone. A sound joins the palette only after the owner approved a mix that used it.

## 3. SFX sources and licence verdicts

| Source | Licence | Verdict |
|---|---|---|
| Own kit: the `sound-effects` skill's `sfx/` (103 files), copied into `<channel>/assets/sfx` | CC0 1.0 (manifest) | **Default.** Bundled files are trimmed previews; fetch the original for the hero hit. |
| Freesound via Openverse (`api.openverse.org/v1/audio/?q=..&license=cc0&source=freesound`) | per file; filter CC0 | **Discovery index.** CC0 only; the owner downloads the original from the landing page. Never ship previews. |
| Freesound API | per file CC0 / BY / BY-NC; original download needs OAuth2 | CC0 only; BY only with a credit line; never NC. |
| ElevenLabs Sound Effects (`eleven_text_to_sound_v3`, always pass the model id) | paid plan = commercial (not Beta) | **Fills palette gaps**, one generation per missing sound, then it lives in the palette. Costs credits: ask. |
| Pixabay SFX | free, commercial, no redistribution | OK; owner downloads in a browser. |
| Mixkit SFX | free for video, no redistribution | OK at runtime only; never commit or bundle. |
| Sonniss GDC bundles | royalty-free, no attribution (older years; 2026 text unread) | Best upgrade for hits and whooshes; ~7.5 GB, owner OKs the download. |
| BBC Sound Effects | personal / research only | **Skip.** |
| Sounds synthesized in code (sine beeps, hums) | - | **Never** for anything the owner hears; the owner called them cheap. |

Two repos, audited read-only (research/05 §2.2):
- **earshot**: installed 2026-12-07 (owner OK) in its own venv `$SHORTS_AI_HOME/venvs/earshot`, pinned v1.0.0,
  `[measure]` only. Run with `EARSHOT_OFFLINE=1`: `earshot measure FILE` gives length, peak, LUFS, attack and
  decay, which is the fast tail check before a file goes in the cue list. `describe`/`match` need the `listen`
  extra (~1.1 GB model download): not installed, ask first. Never use its synthesized sounds for hero moments.
- **sfxwright**: SAFE; **skip the install**. Its three ideas are already here: a cue list with provenance
  (`sounds.json`), an A/V sync check in ms (`mix_qa`), and a "ship" gate that blocks unknown licences
  (`assets-licence.md` must name every file's source and licence before posting).

## 4. Licence log
Every sound and track goes into `assets-licence.md`: file, source page, licence, date checked, edits. A file with
an unknown licence blocks posting. Music: save the licence PDF or page capture next to the track.

## 5. Music sources (shorts go to YouTube AND Instagram)

| Order | Source | Terms that matter | Verdict |
|---|---|---|---|
| 1 | Pixabay Music | free, commercial, no credit; some tracks are Content ID registered | **Default.** Only tracks with the "Content ID registered" mark **off**; save the licence PDF. |
| 2 | Mixkit Music | free for YouTube and social; registering with Content ID forbidden | Good second source. |
| 3 | ElevenLabs Music (`music_v2_5`) | Creator: online commercial use, no attribution, individual use; a monthly minute cap | Custom bed when stock does not fit; send a `composition_plan` on the beat map; ask first (credits). |
| - | YouTube Audio Library | made for YouTube; off-platform use unclear | **Skip** (we cross-post). |
| last | FMA / Jamendo via Openverse | per track CC; many NC | CC0 or CC-BY with credit only. |

YouTube blocks Shorts over 60 s that carry an active claim: keep the file under the house length.

## 6. Picking music (measured, because the agent cannot hear)

Mood comes from the channel's `CHANNEL.md` (Decoded: dark, techy ambient, no vocals; never bright, playful or
"curious"). Filter before the owner hears anything:

| Check | Pass (proposed; tune after 3 shorts) |
|---|---|
| Vocals | none (title, tags, description) |
| Length | ≥ the short + 10 s (room for the offset search) |
| Tempo | 70–100 BPM, or no clear beat |
| Brightness | median spectral centroid under ~2.5 kHz |
| Room for the voice | 1–4 kHz band ≥ 6 dB under the 100–500 Hz band |
| Dynamics | LRA ≤ 6 LU (`ffmpeg -i track -af ebur128 -f null -`) |

```python
import librosa, numpy as np
y, sr = librosa.load(track, sr=22050, mono=True)
bpm = float(librosa.beat.beat_track(y=y, sr=sr)[0]); cen = float(np.median(librosa.feature.spectral_centroid(y=y, sr=sr)))
S = np.abs(librosa.stft(y)) ** 2; f = librosa.fft_frequencies(sr=sr)
band = lambda a, b: 10 * np.log10(S[(f >= a) & (f < b)].sum() + 1e-12)
print(f"{bpm:.0f} BPM, centroid {cen:.0f} Hz, voice room {band(100, 500) - band(1000, 4000):.1f} dB")
```
Send 3 links with mood words, BPM and length, one marked "my pick" and why. Download only after the owner picks
(it is a download: name, source, size). The numbers rank candidates; the owner's ear decides.

## 7. Mix: `sound/mix_short.py`

Copy from `template/channel/videos/_short/sound/`; edit only CONFIG, `CUES` and `BEDS`. It:
- reads `words.ts` (asserts `ESTIMATED = false`) so every cue sits on the same time as the picture;
- builds the SFX stem from the cue table (riser ends on its ref; `align: peak` on request), caps its peak;
- holds the voice at its own level (peak −3 dBFS before the master);
- places the music so its strongest onset lands on `MUSIC_ACCENT` (the reveal word), then ducks it to follow the
  voice: `MUSIC_UNDER` dB under the local voice level while it speaks, `MUSIC_GAP_RISE` dB up in gaps of 0.6 s+,
  attack ~0.1 s with 0.3 s look-ahead, release ~0.5 s; a near-silent `HOLE` before the reveal; 0.6 s fade in,
  1.2 s fade out (values: `house-numbers.md`, Audio: music under voice);
- writes `voice.wav`, `sfx.wav`, `music.wav` (post-gain, pre-master) + `mix-vN.wav` + `sounds.json`;
- masters, muxes onto the premaster (if `PREMASTER` is set) and runs `mix_qa` on the stems and the MP4.

Run: `SHORTS_KIT` set, then `<audio venv python> -I sound/mix_short.py`. It warns when the mix and the picture
differ by more than a frame (fix `FPS`/`TAIL` to match the composition's frame count).

Order of importance in the mix: voice > SFX > music. SFX are not ducked: they are placed in gaps or kept low.

### Voice chain (apply a step only if its measurement says so)
ElevenLabs output is already clean and compressed. Measure, apply, measure again; write both numbers in NOTES.md.

| Step | Apply if | Verify after |
|---|---|---|
| `highpass=f=70` | energy under 70 Hz within 30 dB of the 100–300 Hz band | speech loudness moves < 0.3 LU |
| `equalizer=f=220:t=q:w=1.0:g=-2` | 150–300 Hz more than 4 dB above 1–4 kHz | that ratio down ~2 dB |
| `equalizer=f=3200:t=q:w=1.2:g=1.5` | 2–5 kHz more than 8 dB under 150–300 Hz | ratio up; no new peaks |
| `deesser=i=0.25:m=0.5:f=0.5` | a line's 5–9 kHz energy > 4 dB above the line median | flagged lines within 2 dB |
| `acompressor=threshold=0.1:ratio=2.5:attack=8:release=150:knee=2.8:makeup=1.4` | crest factor over 18 dB, or a wide line spread | crest down 2–4 dB; lines within the house spread |
```bash
ffmpeg -i voice/voice-fixed.wav -af "highpass=f=70,aresample=48000" -c:a pcm_s24le voice/voice-proc.wav
```
(These filters take linear values: threshold 0.1 = −20 dBFS, makeup 1.4 = +3 dB.) Point `VOICE` at the result.

## 8. Master: two-pass loudnorm, then measure the MP4

`mix_short.py` does this; the raw commands, for a manual fix:
```bash
ffmpeg -hide_banner -i mix-v1.wav -af loudnorm=I=-14:TP=-1.5:LRA=7:print_format=json -f null - 2>&1 | tail -12
ffmpeg -i mix-v1.wav -af "loudnorm=I=-14:TP=-1.5:LRA=7:measured_I=<i>:measured_TP=<tp>:measured_LRA=<lra>:\
measured_thresh=<th>:offset=<off>:linear=true:print_format=json,aresample=48000" -c:a pcm_s24le master-v1.wav
```
- Pass 2 must print `"normalization_type": "linear"`. If it says `dynamic` (pumping), the peaks do not fit the
  gain: put `alimiter=limit=<lin>:level=false` in front (limit = TP − gain − 0.5 dB) and redo pass 1. The script
  does this and stops if 4 tries fail.
- The WAV is mastered to TP −1.5 because AAC adds ~0.5 dB; the gate is the MP4 (house: `house-numbers.md`, Audio).
- The `sound-effects` skill's own loudness targets do not apply here; this playbook and house-numbers win.
- `ffmpeg-skill/scripts/loudness.py` fails under `python -I`; use the commands above.

## 9. The `mix_qa.py` gate

```bash
python -I "$SHORTS_KIT/tools/mix_qa.py" stems sound/voice.wav sound/sfx.wav sound/music.wav \
  --sounds sound/sounds.json --mix sound/mix-v1.wav --hole 30.57-31.41 --payoff 44.81
python -I "$SHORTS_KIT/tools/mix_qa.py" final export/<slug>-v1.mp4
```
| Check | On | FAIL means | Fix |
|---|---|---|---|
| music under voice | stems | 5th percentile too close | raise `MUSIC_UNDER`; check the track's loud passages |
| SFX under voice | stems | an SFX within the margin while the voice speaks | lower or move the cue into a gap |
| SFX at line onsets | stems | an SFX loud onto a line (WARN: audible and rising) | cut it (`len`), lower it, move it earlier |
| SFX tail + next line | `sounds.json` | a late peak or a loud tail into the next line | faster file, `len`, `align: peak`, or a longer gap |
| one hit / cue density | `sounds.json` | WARN only | fewer, designed sounds |
| payoff line | `sounds.json` | a cue on the payoff line without approval | remove it, or ask the owner |
| A/V sync | SFX stem | WARN: no onset within 17 ms | check those frames; soft sounds are often missed |
| dead air | stems, MP4 | a silent gap outside the planned `--hole` | music or room tone through the gap |
| clipping / DC | mix WAV | samples at full scale | lower the loudest cue |
| length, audio vs video | MP4 | over the house length; audio offset or > 0.1 s longer | trim the mix; mux with `-t` = picture length |
| loudness, true peak, LRA, mono | MP4 | outside the house targets | re-master; never "close enough" |

Exit code 1 on any FAIL. Fix every FAIL before the owner hears the mix. A FAIL the owner has heard and accepted
at that exact time is logged in NOTES.md with the date; that is the only way past it. The thresholds are first
guesses: log each owner verdict next to the `mix_qa` line it concerns, so they can be tuned (BACKLOG).

## 10. Audio-only fixes: remux, never re-render

Keep `sound/<slug>-vN-premaster.mov` (picture, no audio) for every version. A sound change = edit the cue table,
raise `VERSION`, run `mix_short.py`: it writes a new `export/<slug>-vN+1.mp4` from the same premaster in seconds.
```bash
ffmpeg -i <slug>-v1-premaster.mov -i master-v2.wav -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 320k -ar 48000 \
  -t <picture seconds> -movflags +faststart export/<slug>-v2.mp4
```
Never overwrite a version. Then `mix_qa.py final` on the new file.

## 11. What to send the owner (with vN)
```
v2 is ready: export/bank-card-short-v2.mp4 (sound-only change, picture unchanged).
Changed: the boom after "To answer" is now one short soft thump at 31.4 s.
Measured: -14.1 LUFS, -1.4 dBTP, music 20 dB under the voice, mix_qa 0 fails.
Please listen with headphones at: 1. 31.4 s (the hit)  2. 29.5 s (riser)  3. 14.3 s (loudest)
4. 0.0 s (first sound)  5. 47.3 s (last line, no SFX).
I measured the mix; I can't hear it. Reply "Approve v2" or name the time.
```
For files over the chat preview limit, send a light proxy or say "open it in the app" (`house-numbers.md`).

## Traps
- **A swelling impact.** A file can pass "quiet enough" and still swell 2 s later onto the next line. Tail check
  every file; never trust its name.
- **A chime or click under the payoff.** Literal UI sounds on an emotional line were rejected ("so bad").
- **A sound on every cut / the same pack every time.** Budget, roles, 3 new palette files per short.
- **Picking music by its title.** "Curious Mind" was "Cocomelon". Measure, then the owner's ear.
- **A Content ID registered track.** Blocks a Short over 60 s and claims revenue; check the mark before offering.
- **Mixing to the WAV's numbers.** The gate is the MP4 (Face ID v2 measured −0.9 dBTP: a fail).
- **loudnorm "dynamic".** It pumps; always check `normalization_type`.
- **Re-rendering the picture for a sound fix.** Remux the premaster.
- **Mix and picture lengths differ** (the bank-card mix was 3 frames longer than its premaster): match the frame
  count; mux with `-t`.
- **Editor timelines** (not shorts): deliver video-only + an SFX stem; the owner's voice is already on the timeline.

## Verify before you move on
- [ ] Music: 3 options sent, the owner picked, download OK'd, licence (and Content ID mark off) in `assets-licence.md`.
- [ ] Every cue file passed `mix_qa.py tail`; exactly one `hit`; no unapproved cue on the payoff line.
- [ ] ≥ 3 palette files the last short did not use; no file listed as banned in `sfx-palette.json`.
- [ ] `mix_qa.py stems`: 0 FAIL (or each FAIL accepted by the owner at that time, logged).
- [ ] Two-pass master was `linear`; `mix_qa.py final` on the MP4: loudness, true peak, length, audio vs video PASS.
- [ ] The premaster is kept; no version overwritten.
- [ ] The owner got the MP4, the measurements and 5 timestamps, and the words "I can't hear it".
