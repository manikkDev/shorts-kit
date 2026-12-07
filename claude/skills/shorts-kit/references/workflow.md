# Workflow: one short, from idea to posted

The order below is the main quality and cost control. Most past waste came from doing a step before the one
before it was approved (voicing an unapproved script, building before a plan). Never skip ahead.

Each short lives in `$SHORTS_HOME/<Channel>/videos/<YYYY-MM-DD>-<slug>/` (made from
`template/channel/videos/_short/`). Its `NOTES.md` holds the gate log: every owner OK with its date and the
exact words. A step whose gate is not logged is not done.

## The stages

| # | Stage | Output (in the short's folder) | Gate (who says yes) | Playbook |
|---|---|---|---|---|
| 0 | Start: load this skill, the channel's `CHANNEL.md`, the last short's `NOTES.md`, `INBOX.md` | - | - | this file |
| 1 | Topic: 3 scored candidates, one marked "my pick" | `../../topics.md` row | **Owner picks** | `ideas-strategy.md` |
| 2 | Facts: every number with a source URL, myths listed | `facts.md` | self: no unsourced number | `script-hooks.md` |
| 3 | Script: 3 hooks (one marked), beat table Time / VO / On-screen / SFX idea, voice text; `voice_qa.py pre` passes | `script.md`, `voice/script.voice.txt` | **Owner: "Script OK, hook N"** | `script-hooks.md`, `voice.md` |
| 4 | Music options: 3 tracks with links (one marked), licence checked | `music-options.md` | **Owner picks** (send with stage 3 or 5) | `sound.md` |
| 5 | Voice: ONE take, transcribe, `voice_qa.py post`, free fixes, re-take only flagged lines | `voice/` | **Owner: "Voice OK"** after hearing it | `voice.md` |
| 6 | Word times from the real take | `words.ts` (never `estimate` for a build) | self | `voice.md` |
| 7 | Assets: shot needs → `asset_hunt.py` → contact sheet → pick → licence log; downloads listed | `assets/`, `assets-licence.md` | **Owner OK for downloads** (name, source, size) | `assets.md` |
| 8 | PLAN: look name, colour script, hero objects, shot list on real word times, camera per beat, motivated transitions, caption system, SFX plan, asset list | `PLAN.md` | **Owner: "Plan OK"** | `art-direction.md` |
| 9 | Style frames: 5–6 key frames with real captions + one Opus critic pass, fix A/B | `review/style-frames.jpg` | **Owner: "OK, build it"** | `art-direction.md`, `review.md` |
| 10 | Build in groups of shots; stills at in / hold / out of every beat; craft checklist per shot | composition | self | `motion-craft.md`, `build-render.md` |
| 11 | v1 review: contact sheet + phone sheet, one Opus critic pass, fix A/B | `review/` | self | `review.md` |
| 12 | Render chunked → premaster; frame scan (no black/blank); mix + master + `mix_qa` | `export/<slug>-v1.mp4` + preview | **Owner reviews** | `build-render.md`, `sound.md` |
| 13 | Changes → vN (audio-only = remux the premaster) | `export/<slug>-vN.mp4` | **Owner: "Approve"** | - |
| 14 | Post: host, Buffer YT + IG, verify, queue, notes | queue item `scheduled` | only the approved file | `posting-analytics.md` |
| 15 | After 48 h and 7 d: read metrics, log the experiment, lessons to `INBOX.md` | `experiment-log.md` | - | `posting-analytics.md` |

Owner round trips per short (aim): topic → script + music → voice → plan → style frames → v1 → approve.
Batch questions into one message where the order allows it (script and music options together).

## Gates, in plain terms
1. **Paid or slow steps wait for their gate.** No voice credit before "Script OK"; no build before "Voice OK",
   "Plan OK" and "OK, build it"; no download before the owner OKs it; no schedule before "Approve" of that exact
   file.
2. **An OK is for one step and one version.** "Approve v2" does not approve v3.
3. **Free steps run ahead.** Facts, `voice_qa.py pre`, asset searches, word-time estimates for planning and
   contact sheets cost nothing: do them without asking.
4. **The owner's taste beats the critic.** One critic pass per stage, then show the owner. Keep the pre-critic
   version when a critic changes the concept; the owner preferred it twice.

## Credit and time budget per short
| Item | Budget |
|---|---|
| ElevenLabs | one full take (≈ 800–950 credits) + line fixes (≈ 1,200 per short); ask before passing 1,800 |
| Critic agents | 2 (style frames, v1), on Opus |
| Full renders | 1 per version; audio-only changes are a remux |
| Owner time | about 10 minutes of reading and listening |

## Sessions and handoff
- One short per session when possible. After each gate, update `NOTES.md` (gate log + "next step") so a new
  session can continue from the file alone.
- Long background work (renders, transcription): stay in the turn, report progress and an estimate; never end
  silently while something runs.
- A lesson that helps any short goes into `INBOX.md` the same day (one dated line with the evidence). A fact
  only true for one channel goes into that channel's `CHANNEL.md`.

## Making a stock of shorts
Two posts a day needs a queue: keep at least 2 approved shorts scheduled. When the queue is low, say so at
the start of the session and propose the next topic before anything else.
