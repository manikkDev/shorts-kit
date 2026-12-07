# Voice: from an approved script to word times

Stages 3 (voice text), 5 (voice) and 6 (word times) of `workflow.md`. Outputs in `voice/`: `script.voice.txt`,
`take1.*`, `voice-fixed.wav`, `voice-fixed.words.json`, `take1.qa.md`, and the `words.ts` the video reads.
Gates: **owner "Script OK, hook N"** before any credit; **owner "Voice OK"** after hearing the voice alone.
Every number (model, settings, tag counts, budget) lives in `house-numbers.md` (Voice); this file links to it.
Evidence: `research/05-voice-sfx-music-mix.md` §1 and §5, `research/02` §B3.

The agent cannot hear. Each step below either measures the take or hands a precise timestamp to the owner's ear.

## 1. The order at a glance

| # | Step | Tool | Costs | Gate |
|---|---|---|---|---|
| 1 | Plan check: plan, credits left, no Beta label | ElevenLabs connector `account_get_usage` | free | self |
| 2 | Write `script.voice.txt` (rules §4) | - | free | - |
| 3 | `voice_qa.py pre` | `tools/voice_qa.py` | free | "OK to generate", 0 errors |
| 4 | Dry run, then ONE full take | `tools/el_tts.py` | ~1 credit per character | owner's "Script OK" logged |
| 5 | Transcribe the take | `tools/transcribe.py` via `safe_run.py` | free | - |
| 6 | `voice_qa.py post` → RETAKE / POST-FIX / LISTEN | `tools/voice_qa.py` | free | every RETAKE verified (§8) |
| 7 | Free fixes (pauses, start, end) | `tools/voice_edit.py` | free | - |
| 8 | Re-take only verified RETAKE lines, within 2 h | `el_tts.py --lines` | credits | budget cap |
| 9 | Splice + loudness match, re-check | `voice_edit.py` replace, `voice_qa.py post` | free | RETAKE = 0 |
| 10 | Owner hears the voice alone with LISTEN times | message (§11) | - | **"Voice OK"** |
| 11 | `words.ts` from the real take | `tools/words_ts.py align` | free | `ESTIMATED = false` |

Never run step 4 before the owner's "Script OK" is in `NOTES.md`. Free steps (1–3, `words_ts.py estimate` for
planning) run ahead without asking.

## 2. Model choice

| Model | Use | Why |
|---|---|---|
| `eleven_v4` | **Default for every final take** | Best human delivery with audio tags; request stitching works. |
| `eleven_v3` | Fallback if v4 is down or fails one line twice after a rewrite | Tags work; no stitching, so re-take lines with `--context-text`. Never mix v3 and v4 inside one short. |
| `eleven_v4_turbo` | Tag experiments only (half price) | "May sound different" from v4: never in a final take. |
| `eleven_multilingual_v2`, `eleven_flash_v2_5` | **Never for a tagged script** | They read `[tags]` out loud. `el_tts.py` refuses them when the text has a tag. |
| Kokoro (local, free) | Only so the owner can hear the flow of a draft | The owner rejected it as a voice ("lame, no natural flow"). Never posted. |

The channel's `voice.json` holds the model, voice id and settings (values: `house-numbers.md`, Voice). A channel
changes its voice only in `voice.json` and `CHANNEL.md`, never inside one short.

```json
{"provider": "elevenlabs", "voice_id": "<id from the voice card>", "model": "eleven_v4",
 "settings": {"stability": 0.45, "similarity": 0.80}, "output_format": "mp3_44100_192", "language_code": "en",
 "pronunciation_dictionaries": [], "takes_per_call": 1}
```

Example: Swertz Decoded uses Declan Sage (a Voice Library voice). Record the voice's notice period from its card in
`CHANNEL.md` and keep one backup voice tested once, because a library voice can be withdrawn.

## 3. Creator plan facts (read 2026-12-07; check the pricing page once a quarter)

| Fact | Value / rule |
|---|---|
| Price and credits | $22 a month, 121,000 credits; 5 requests at once |
| Rollover | unused credits roll over for up to 2 months, capped at 2× the monthly quota; lost on downgrade or cancel |
| Formats | `mp3_44100_192` is the best on Creator; 44.1 kHz PCM needs Pro. Decode once to WAV and edit the WAV |
| Commercial use | every paid plan is commercial **except Beta Services**. Before a take, check the model picker shows no alpha / beta / preview label on the model you use |
| Free-plan audio | stays non-commercial after the upgrade. A short voiced on the free plan keeps its "elevenlabs.io" credit line |
| After cancelling | audio made while subscribed stays usable commercially |
| Credit cost | 1 credit per character on v4 / v3 (assume tags and spaces count; `voice_qa pre` prints the total); turbo 0.5 |

Cost per short (research/05 §5): one take ≈ 800–950 characters = credits; ~2 line fixes ≈ 250; total ≈ 1,200.
The house budget and the hard cap are in `house-numbers.md` (Voice); `el_tts.py` warns above the cap. At that
rate Creator covers ~60 shorts a month with ~45,000 credits to spare (rollover).

## 4. Writing `voice/script.voice.txt`

One spoken line per text line, the same words as the VO column of `script.md`. `voice_qa.py pre` enforces most
of this; the rest is yours.

| Rule | Do | Don't |
|---|---|---|
| Numbers | words: "thirteen million", "eighteen thirty-one" | digits, "13M", "1831" (captions get digits from `display.json`, §10) |
| Units and symbols | "per cent", "centimetres", "plus" | `% / + = & $ # ° ×` |
| Tags | one mood tag at the start of a line; counts in `house-numbers.md` (Voice) | two mood changes in one sentence; hyphenated tags |
| Tested tags | often: `[curious]` `[quietly]` `[softly]` `[slowly]` `[thoughtful]` `[warmly]` `[cautiously]`; once per short: `[dramatically]` `[whispers]` `[awe]` `[surprised]` `[exhales]` `[chuckles]` | `[shouting]` `[laughs]` `[excited]` `[sarcastic]` and sound tags (`[music]`, `[applause]`): the never list in `voice_qa.py` |
| Pauses | `[short pause]` / `[pause]` / `[long pause]`, or an ellipsis `…`, or a new line | `<break time>` (does nothing on v4) |
| Emphasis | CAPS on the 1–2 words that carry the reveal ("and the chip WAKES up") | CAPS on acronyms you want spelled (they are fine as acronyms) |
| Ellipses | at most the house count; each one is a planned pause that `voice_qa post` checks | an ellipsis for decoration |
| Punctuation | full stops and question marks; short spoken sentences ("After one day? Eleven kilometres.") | `!` (the voice sounds forced), semicolons, brackets |
| Names and brands | a pronunciation dictionary alias in the channel's ElevenLabs dictionary (free per use) | spelling words wrongly to force a sound |

Energy: plan a rising curve across the script (calm hook, building middle, warm payoff), set with tags and line
breaks. v4 ignores `style`, `speed` and `use_speaker_boost`; pace comes only from tags, punctuation and lines.

## 5. `voice_qa.py pre` (free)

```bash
python -I "$SHORTS_KIT/tools/voice_qa.py" pre voice/script.voice.txt
```
It prints lines, words, tags, the estimated length and the credits for one take, then `RESULT: OK to generate` or
`FIX the errors`. Zero errors is the gate (owner-taste gate 7). Fix each warning, or write in `NOTES.md` why it
stays. It does not check style, facts or the hook (`script-hooks.md` does).

## 6. ONE take with `el_tts.py` (direct API, with timestamps)

```bash
python -I "$SHORTS_KIT/tools/el_tts.py" voice/script.voice.txt voice/take1 --dry-run   # free: body, chars, credits, key present?
python -I "$SHORTS_KIT/tools/el_tts.py" voice/script.voice.txt voice/take1             # the paid take
```
- It reads `voice.json` from the channel folder (walks up from the script), the key from `ELEVENLABS_API_KEY`
  (macOS: Keychain item `shorts-kit.ELEVENLABS_API_KEY`). It never prints the key.
- Seed: fixed per short, default the short's date (`2026-12-08` → `20261208`). Repeatability is best-effort only.
- It writes `take1.mp3`, `take1.request-id.txt`, `take1.el-words.json` (`{"words": [[w, s, e], ...]}` with tags
  dropped, plus the raw alignment) and `take1.settings.json` (model, seed, settings, time). It refuses to overwrite.
- Before the paid call: the dry-run credit estimate must match `voice_qa pre`, and "key present: True".

**Fallback: the ElevenLabs connector** (speech tool) when the API key is missing or the API fails. Always set
`generations_count: 1` (its default of 2 doubles the cost). It has no seed, no request id and no timestamps, so line
re-takes use `--context-text` and word times come from the transcript. Log "connector take" in `NOTES.md`.

## 7. Transcribe, then `voice_qa.py post`

```bash
python -I "$SHORTS_KIT/tools/safe_run.py" -- <whisper venv python> -I "$SHORTS_KIT/tools/transcribe.py" voice/take1.mp3 voice/take1.json
python -I "$SHORTS_KIT/tools/voice_qa.py" post voice/script.voice.txt voice/take1.mp3 voice/take1.json --min 45 --max 58
```
(`--min/--max`: the spoken length from `house-numbers.md`, Format.) It writes `take1.qa.md` with three lists:

| List | Means | Action |
|---|---|---|
| RETAKE | wrong, missing or extra words, a tag read aloud, clipping | verify (§8), then re-take only those lines (§9) |
| POST-FIX | pause too long or short, silence at the start or end | free edit with `voice_edit.py` (§8) |
| LISTEN | unsure words, a line much faster, slower, louder or quieter | goes to the owner with timestamps (§11) |

Run it straight after the take: the 2-hour stitching window starts with the take.

## 8. Verify every RETAKE, then fix pauses for free

Whisper invents words (it heard "thank you" in a silence and "three-D" for "3D"). A RETAKE is real only when the
alignment and the audio agree with it:
1. Open `take1.el-words.json` at the flagged time. The script word is there with a normal length (≥ 0.08 s)?
2. The audio has voice at that time (`voice_qa`'s silence list does not cover it)?
3. Whisper's confidence on the "wrong" word is below 0.7, or the "error" is a spelling variant (numbers, hyphens)?
If 1 and 2 hold and 3 explains it: move it to LISTEN, not RETAKE. Write the verdict per line in `NOTES.md`.
Spending credits on a false RETAKE is a defect.

POST-FIX with `voice_edit.py` (all times in the original take; every cut point inside a silence from `take1.qa.md`):
```json
{"trim_start": 0.05, "insert": [[11.82, 0.35]], "remove": [[41.90, 42.23]]}
```
```bash
python -I "$SHORTS_KIT/tools/voice_edit.py" voice/take1.mp3 voice/take1.el-words.json voice/edits.json \
  voice/voice-fixed.wav voice/voice-fixed.words.json
```
5 ms fades at every join; the word times move with the edit. A planned pause that did not land is fixed by an
insert (free); never by a re-take.

## 9. Line re-takes (credits), within 2 hours

```bash
python -I "$SHORTS_KIT/tools/el_tts.py" voice/script.voice.txt voice/take1 --lines 7,10 --take voice/take1 --dry-run
python -I "$SHORTS_KIT/tools/el_tts.py" voice/script.voice.txt voice/take1 --lines 7,10 --take voice/take1
```
- `--take` sends the take's request id as `previous_request_ids` (stitching) with the same model, voice, settings
  and seed. Output: `take1-L07.mp3` (+ request id, words, settings) per line.
- Older than 2 h: the tool stops; use `--context-text` (sends the plain neighbour lines as `previous_text` /
  `next_text`). Whether that text is billed is unverified: read `account_get_usage` before and after the first one.
- A line that fails twice: rewrite it (shorter, a different first word) and get the owner's OK on the new words
  before a third take. Still failing: the owner records the line and Speech to Speech converts it (rare).
- Re-take a line for a pace or loudness LISTEN item only when the owner asks after hearing it.

Splice with `voice_edit.py` `replace` (both ends inside the silences around the old line):
```json
{"insert": [[11.82, 0.35]], "replace": [[30.60, 32.20, "take1-L10.mp3", "take1-L10.el-words.json"]]}
```
- The new line is gain-matched to the old line's voiced level. If the old line was the problem (voice_qa said
  "4.9 dB louder"), add `"neighbours"` as a 5th value to match the take 4 s either side.
- Same format check: same `output_format`, decoded the same way (the tool decodes both with ffmpeg).
- Then transcribe `voice-fixed.wav` and run `voice_qa.py post` on it until RETAKE = 0.

## 10. Word times: `words.ts`

```bash
python -I "$SHORTS_KIT/tools/words_ts.py" align voice/script.voice.txt voice/display.json \
  <channel>/remotion/src/shorts/<slug>/words.ts --words voice/voice-fixed.words.json
```
- `display.json` maps spoken phrases to caption text in script order: `[["thirteen million", "13 million"],
  ["eighteen thirty-one", "1831"]]`. One caption word then spans the whole phrase.
- Timing source: the ElevenLabs alignment (exact for the text sent). It cannot show a skipped or extra word;
  that is why the transcript + `voice_qa post` stay the gate.
- `estimate` mode is for planning only. A build and the mix assert `ESTIMATED = false`.

## 11. What to send the owner (stage 5 message)

```
Voice take 1 is ready (eleven_v4, seed 20261208, 812 credits; 108,400 left).
Listen: voice/voice-listen.mp3 (the voice alone, no music).
Fixed for free: 2 pauses lengthened (11.8 s, 48.7 s). Re-taken: line 10 (a word was missing), 120 credits.
Please listen closely at:
1. 17.8 s "thirteen million": fast line (+28 %)
2. 31.4 s "WAKES": the emphasis
3. 47.3 s: the last line, warm and slower
I measured the take; I can't hear it. Reply "Voice OK" or tell me the line.
```
Send a light mp3 (`ffmpeg -i voice-fixed.wav -b:a 128k voice-listen.mp3`). Log the reply in `NOTES.md`.

## Traps
- **Voicing an unapproved script.** GPS v4/v5 takes (~1,770 credits) were thrown away. "Script OK" first.
- **Trusting the checker.** A Whisper "missing word" is often a hallucination: verify against the alignment (§8).
- **Re-taking to fix a pause.** Pauses are free in the edit; a take does not land them more reliably.
- **Mixing models, seeds or voices** inside one short: the splice sounds like two people.
- **Stitching after 2 h.** The request ids expire; use `--context-text` and say so in `NOTES.md`.
- **Re-encoding the mp3 in steps.** Decode once (the tools do), edit the WAV, encode once at the end.
- **The connector's default of 2 generations.** Always `generations_count: 1`.
- **Alignment word count ≠ script word count** (hyphens: "thirty-one"): `words_ts.py align` stops. Make
  `voice-fixed.script-words.json` with the script's tokens and the alignment's times, then align against it.
- **Printing the key or a header with it.** The tools never do; do not add debug prints.

## Verify before you move on
- [ ] `NOTES.md` has the owner's "Script OK, hook N" before any credit, and `account_get_usage` was read.
- [ ] `voice_qa.py pre`: "OK to generate", 0 errors; dry-run credits match.
- [ ] One take; `take1.mp3`, `.request-id.txt`, `.el-words.json`, `.settings.json` saved.
- [ ] `voice_qa.py post` on the final WAV: RETAKE = 0; every RETAKE that was skipped has a written verdict.
- [ ] Voice starts by the house voice-start time; spoken length inside the house range (`house-numbers.md`).
- [ ] Credits used this short are under the house cap; the number is in `NOTES.md`.
- [ ] The owner heard the voice alone with LISTEN times and said "Voice OK" (logged with the date).
- [ ] `words.ts` says `ESTIMATED = false` and was made from `voice-fixed.words.json`.
