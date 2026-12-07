# Shorts Kit

Everything needed to make faceless vertical shorts (YouTube Shorts + Instagram Reels) with Claude on any
computer, Windows or Mac: the tools and their exact versions, the Python venvs, the Remotion template, the
skills and playbooks, the MCP servers, the settings, a channel template and the own tools.

It is a living kit. Every short makes it better: lessons go into it the day they are learned, and every
machine picks them up with one command. **Keep this repository private** (see `NOTICE.md`).

## Agent: start here

You were given this repo's link on a fresh (or existing) Windows PC or Mac. Do exactly this, in order:

1. **GitHub sign-in.** Run `gh auth status`. If gh is missing, install it (`winget install -e --id GitHub.cli` /
   `brew install gh`). If it is not signed in, ask the owner to run `gh auth login` and `gh auth setup-git`
   themselves. Never handle the sign-in, a password or a code yourself.
2. **Clone** into the shorts home:
   - Windows: `gh repo clone <owner>/shorts-kit "D:\Ai Content Creation\shorts-kit"` (another drive is fine;
     the parent folder becomes `SHORTS_HOME`).
   - Mac: `mkdir -p ~/ShortsStudio && gh repo clone <owner>/shorts-kit ~/ShortsStudio/shorts-kit` (never inside
     Documents or Desktop: iCloud syncs those).
3. **Show the plan first**, then install:
   - Windows: `powershell -ExecutionPolicy Bypass -File setup\install.ps1 --dry-run --yes`, then the same without
     `--dry-run` (keep `--yes` only if the owner agreed to every install in the plan).
   - Mac: `bash setup/install.sh --dry-run --yes`, then `bash setup/install.sh --yes` (Homebrew asks for the Mac
     password once: that is the owner's to type). Full Mac guide: `setup/MAC.md`.
   Add `--with-optional` only when the owner wants the Kokoro voice venv, model pre-downloads, the account
   plugins via the CLI or the optional ffmpeg-skill MCP.
4. **Read the doctor table** the installer prints (or run `python setup/kit.py doctor`; Mac: `python3`). Fix every
   FAIL with the command in its row.
5. **Walk the owner through the printed manual steps** (connectors, Claude sign-in, Premiere, Buffer, keys,
   restart). Keys are typed by the owner into `setup/secrets/set-secret.*`, never pasted into chat. Then confirm
   the connectors with `session_connectors_status`.
6. A channel: `python setup/kit.py new-channel "<Name>" --slug <slug>`, then fill `CHANNEL.md`, `brand.json`,
   `voice.json` and `posting.json` with the owner (Buffer and ElevenLabs ids via the connectors, read-only).

Never run a real install step, download, plugin or MCP change the owner has not seen in the dry-run plan.

## Set up a computer (by hand)

- **Windows:** install Git and GitHub CLI (`winget install -e --id Git.Git` and `GitHub.cli`), `gh auth login`,
  clone (step 2 above), then `powershell -ExecutionPolicy Bypass -File setup\install.ps1`.
- **Mac:** follow `setup/MAC.md` (Command Line Tools, Homebrew, gh, clone, `bash setup/install.sh`).

The installer asks before each install (`--yes` skips the questions) and is safe to rerun: each step checks
first and only does what is missing.

## Every day

- **Make a short:** open the channel folder (`$SHORTS_HOME/<Channel>/`), start Claude there and say what you
  want ("next Decoded short", "three topic ideas"). The `shorts-kit` skill routes the work.
- **Keep machines in step:** after the kit changed on one machine, commit and push it there, then on the other
  run `python setup/kit.py sync` (pull, relink, refresh, quick check).
- **Something wrong?** `python setup/kit.py doctor` lists every piece as ok / WARN / FAIL with the fix.

## Commands

All are `python setup/kit.py <command>` (Mac: `python3`). Add `--dry-run` to see without doing.

| Command | What it does |
|---|---|
| `install` | Everything, in order: tools, Claude Code, venvs, models, Remotion, fonts, Premiere bridge, links, LOCAL.md, global CLAUDE.md block, settings, plugins, MCP servers, environment. `--only a,b` / `--skip a,b` pick steps; `--with-optional` adds the extras; `--as-platform darwin` (with `--dry-run`) shows the Mac plan. |
| `doctor` | Checks every piece and says how to fix what is wrong (`--ci`: report only). |
| `status` | Version, uncommitted kit edits, commits to push or pull, links, channels. |
| `sync` | Pull the kit and refresh this machine. |
| `link` / `unlink` | Link the kit's skills into `~/.claude/skills` and its agents into each channel (or turn links into copies). |
| `local-md` | Rewrite each skill's `LOCAL.md` (this machine's paths; `--force` to replace). |
| `secrets status` / `secrets check` | Which keys are set, and whether they work. Never shows a value. |
| `new-channel "<Name>" [--slug s]` | A channel folder in `SHORTS_HOME` from `template/channel` + `template/remotion`, with git init. |
| `fonts` | Install the kit's fonts for this user (Premiere needs OS fonts). |

## What is inside

```
claude/
  skills/            shorts-kit (router + playbooks: load it first) and 27 vendored skills (Remotion, motion,
                     three.js, ffmpeg, sound effects, hooks); sources in setup/skills.lock.json
  agents/            worker agents (linked into each channel's .claude/agents)
  scheduled-tasks/   prompt templates (daily Buffer top-up)
  CLAUDE.global.md   the block kit.py puts in ~/.claude/CLAUDE.md
  settings.json      Claude Code preferences merged into every machine (missing keys only)
tools/               own tools in Python (transcribe, safe_run, render_chunks, stills, review_kit, mix_qa, ...)
template/channel/    what every new channel starts with; template/remotion/ the Remotion project
assets/fonts/        OFL fonts installed per user
setup/               kit.py, installers, manifest (every pin), requirements/, secrets scripts, MAC.md
research/            the evidence behind the playbooks
.github/workflows/   setup-test: dry-run install + doctor on clean Windows and Mac runners
```

## Where things go on a machine

| Env var | Meaning | Windows default | Mac default |
|---|---|---|---|
| `SHORTS_KIT` | this repo | `D:\Ai Content Creation\shorts-kit` | `~/ShortsStudio/shorts-kit` |
| `SHORTS_HOME` | channels root (the kit's parent folder) | `D:\Ai Content Creation` | `~/ShortsStudio` |
| `SHORTS_AI_HOME` | venvs, models, caches | `%SHORTS_HOME%\_shorts-ai` | `~/ShortsStudio/_shorts-ai` |
