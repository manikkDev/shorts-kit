---
name: shorts-kit
description: The owner's short-form video kit - how this owner makes faceless vertical shorts (YouTube Shorts + Instagram Reels) with Remotion motion graphics, an ElevenLabs voice, designed SFX and music, and Buffer posting; what the owner accepts and rejects, the gated workflow, the single house-numbers file and the playbooks for ideas, script and hooks, voice, assets, art direction, motion craft, captions, sound, build and render, review, posting and analytics. Load it FIRST for ANY short-form video work - picking a topic, writing a script or hook, voicing, finding images or footage, planning, style frames, building or fixing a Remotion short, captions, SFX, music, mixing, rendering, reviewing, posting, reading analytics, starting a new channel - then load the playbook and domain skill it points to. Also use it to record a lesson (INBOX.md) or to change the kit itself.
---

# Shorts Kit

The owner's way of making shorts with AI agents: the setup on every machine, the gated workflow, the owner's
taste, the playbooks, a channel template, a Remotion template and the tools. Distilled from the first Swertz
Decoded shorts (2026-12) and meant to get better with every short.

Kit root: `$SHORTS_KIT` (a git repo). Channels: `$SHORTS_HOME/<Channel>/`. Machine-local venvs and models:
`$SHORTS_AI_HOME`. Everything under `~/.claude/skills/` that this kit owns is a link into it, so editing a skill
edits the kit.

## Start of every session
1. Read `references/owner-taste.md` (once per session) and `references/workflow.md`.
2. Read the channel's `CHANNEL.md` (look, voice, music mood, posting, overrides) and the current short's
   `NOTES.md` (gate log + next step). No channel yet: `python "$SHORTS_KIT/setup/kit.py" new-channel "<Name>"`.
3. Find the stage in the routing table; read that playbook BEFORE acting, then the domain skill it names.
   Where a domain skill disagrees with a playbook, the playbook wins; numbers come only from
   `references/house-numbers.md`.
4. Tools: `$SHORTS_KIT/tools/` (run with the venv python named in each tool's header; `LOCAL.md` in this folder
   has this machine's paths).

## The rules that matter most
- Follow the stage order and log every owner OK in `NOTES.md`. Free steps run ahead; paid and slow steps wait.
- Quality is the default: art direction, real assets, a designed caption style, a camera plan, sound design and
  style frames come before any full build. Never deliver "good enough".
- One idea per frame, a picture for every idea, nothing on screen before the voice says it.
- One critic pass per stage; the owner's taste beats the critic.
- The agent cannot hear: measure every sound (`mix_qa.py`) and let the owner's ear decide.
- Protect the PC: heavy jobs through `safe_run.py`, renders chunked, never two heavy jobs at once.
- Never overwrite a version, never post without "approve" of that exact file, never print a secret.

## Routing
| The task | Playbook (`references/`) | Domain skills and tools |
|---|---|---|
| Plan a short, gates, sessions, the kit itself | `workflow.md` | - |
| Anything the owner will see or hear | `owner-taste.md` | - |
| Any number (sizes, timings, loudness, budgets) | `house-numbers.md` | - |
| Topic ideas, channel strategy, series, policy | `ideas-strategy.md` | storytelling-hooks |
| Facts, script, hooks, re-hooks, endings | `script-hooks.md` | storytelling-hooks; `tools/voice_qa.py pre` |
| Voice: ElevenLabs take, line fixes, word times | `voice.md` | `tools/el_tts.py`, `transcribe.py`, `voice_qa.py`, `voice_edit.py`, `words_ts.py` |
| Images, photos, icons, 3D, footage, licences | `assets.md` | `tools/asset_hunt.py` |
| Look, colour script, backgrounds, PLAN.md, style frames | `art-direction.md` | motion-art-direction, color-motion, shot-composition, cinematic-camera |
| Animation, keyframes, easing, camera, transitions | `motion-craft.md` | animation-principles, cinematic-camera, remotion-best-practices; template `src/lib/motion-kit.ts` |
| Captions and on-screen type | `captions.md` | kinetic-typography; template `src/lib/Captions.tsx` |
| SFX, music, mix, master | `sound.md` | sound-effects, ffmpeg-skill; `tools/mix_qa.py` |
| Build, stills, render, PC safety | `build-render.md` | remotion-best-practices, remotion-render, threejs-*; `tools/safe_run.py`, `render_chunks.py`, `stills.py` |
| Critic passes, contact sheets, QA | `review.md` | `tools/review_kit.py`; agent `shorts-critic` |
| Titles, captions, Buffer, AI labels, analytics | `posting-analytics.md` | `tools/host_media.py`; Buffer connector |

## Learning: the kit gets better with every short
- A lesson that would help ANY short goes into `INBOX.md` the day it is learned: one dated line with the evidence.
  Channel-only facts go into that channel's `CHANNEL.md`.
- When the inbox passes about ten lines, move each into its playbook (a rule, a trap or a check) or `BACKLOG.md`.
- A skill that states something false gets fixed in the skill, with the reason in the commit message.
- Kit changes: `python "$SHORTS_KIT/setup/kit.py" status`; commit with a message that says why; push only when
  the owner says; the other machine runs `kit.py sync`.

## What is where
- `references/` playbooks · `INBOX.md` new lessons · `BACKLOG.md` planned changes.
- `$SHORTS_KIT/template/channel/` new-channel overlay (incl. `videos/_short/` per-short templates).
- `$SHORTS_KIT/template/remotion/` the Remotion project template with the house motion and caption library.
- `$SHORTS_KIT/tools/` the own tools · `$SHORTS_KIT/research/` the evidence behind the playbooks.
- `$SHORTS_KIT/setup/` machine setup (`kit.py`, installers, secrets scripts, `MAC.md`).
