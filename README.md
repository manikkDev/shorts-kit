# Shorts Kit

Everything needed to make faceless vertical shorts (YouTube Shorts + Instagram Reels) with Claude, on a
Windows PC or a Mac: the workflow and its owner gates, the playbooks, the house numbers, the skills, the tools,
the Remotion template, the Python environments, the MCP servers and the settings. One command sets up a
machine; one command keeps two machines in step.

It is a living kit: every short makes it better. Lessons go in the day they are learned (`INBOX.md`), and every
machine picks them up with `kit.py sync`. **Keep this repository private** (see `NOTICE.md`).

- Repo: `https://github.com/manikkDev/shorts-kit` (private)
- Version: see `VERSION`; history in `CHANGELOG.md`
- Mac step-by-step with troubleshooting: `setup/MAC.md`

---

## Contents

1. [Agent: start here](#1-agent-start-here)
2. [What you need before you start](#2-what-you-need-before-you-start)
3. [Set up a Windows PC](#3-set-up-a-windows-pc)
4. [Set up a Mac](#4-set-up-a-mac)
5. [What the installer does, step by step](#5-what-the-installer-does-step-by-step)
6. [The steps only you can do](#6-the-steps-only-you-can-do)
7. [Check that it worked](#7-check-that-it-worked)
8. [Channels: make one, or bring one to a new machine](#8-channels-make-one-or-bring-one-to-a-new-machine)
9. [Every day](#9-every-day)
10. [Two machines: keeping them in step](#10-two-machines-keeping-them-in-step)
11. [Commands](#11-commands)
12. [What is inside](#12-what-is-inside)
13. [Where things go on a machine](#13-where-things-go-on-a-machine)
14. [Keys and secrets](#14-keys-and-secrets)
15. [Troubleshooting](#15-troubleshooting)
16. [Rules that never change](#16-rules-that-never-change)

---

## 1. Agent: start here

You were given this repo's link on a Windows PC or a Mac (fresh or already used). Follow these steps in order.
Talk to the owner in simple English and short numbered steps (English is not their first language).

1. **Find out where you are.** Check the OS. On Windows: `winget --version`. On a Mac:
   `xcode-select -p` and `brew --version`. Tell the owner what is missing.
2. **GitHub sign-in.** Run `gh auth status`.
   - gh missing: Windows `winget install -e --id GitHub.cli`; Mac see section 4, Part A.
   - Not signed in: ask the owner to run `gh auth login` and then `gh auth setup-git` **themselves**. Never type
     a password, a one-time code or a token yourself.
3. **Clone the kit** (section 3 or 4 shows the exact folder). If the folder already exists, do not clone again:
   run `python setup/kit.py sync` in it instead (Mac: `python3`).
4. **Show the plan first.** Run the installer with `--dry-run --yes`. It changes nothing and prints every
   download and change. Show the owner the big items: the Python environments (Windows with an NVIDIA GPU: about
   2.5 GB for CUDA Whisper), Remotion (about 1 GB), the Premiere bridge. Ask for an OK.
5. **Install.** Run the same command without `--dry-run`. Keep `--yes` only if the owner OK'd everything in the
   plan. Without `--yes` the installer asks before each install.
6. **Read the doctor table** at the end (or run `kit.py doctor`). Every FAIL line says the command that fixes it.
   Run those, then the doctor again, until it shows 0 FAIL.
7. **Walk the owner through section 6** (the steps only they can do: Claude sign-in, connectors, keys,
   Premiere, restart). Keys go in through the hidden prompt of `setup/secrets/set-secret.*`, never through chat.
8. **Restart.** The owner quits the Claude app completely and reopens it (new environment variables and MCP
   servers load only at start). Then, in a new session, run `session_connectors_status`: every required
   connector must say "connected".
9. **Channels** (section 8): make a new one with `kit.py new-channel`, or bring an existing one over.
10. **Do not** turn on the daily posting task on this machine unless the owner says this machine is the one
    that posts (section 10).

Never run a real install, download, plugin change or MCP change that the owner has not seen in the dry-run plan.

---

## 2. What you need before you start

| Need | Windows | Mac |
|---|---|---|
| OS | Windows 10/11 with `winget` (comes with Windows 11; else "App Installer" from the Microsoft Store) | macOS on Apple Silicon (M1 or newer) |
| Free disk | about 10 GB (CUDA Whisper alone is ~2.5 GB) | about 6 GB |
| RAM | 16 GB works; the kit's tools guard memory (`tools/safe_run.py`) | 16 GB recommended |
| GPU | an NVIDIA GPU makes transcription fast (CUDA); without one the CPU build is used | CPU build (Apple GPUs are not used by Whisper here) |
| Accounts | Claude (the app), GitHub (access to this private repo), ElevenLabs (paid plan for posted voice), Buffer, Higgsfield | same |
| Optional | Adobe Premiere Pro (Creative Cloud) | same |

The installer itself installs: Git, GitHub CLI, Python 3.13, Node.js (LTS / 22), uv, FFmpeg, the Claude Code CLI.
You only need Git and GitHub CLI by hand to clone the repo.

---

## 3. Set up a Windows PC

Open **PowerShell** (Start > type "PowerShell" > Enter). Run one line at a time.

**Step 1. Git and GitHub CLI**

```powershell
winget install -e --id Git.Git
```
```powershell
winget install -e --id GitHub.cli
```

Close PowerShell and open a new one (so it finds the new programs).

**Step 2. Sign in to GitHub** (the owner does this: a browser opens, then type the code it shows)

```powershell
gh auth login --hostname github.com --git-protocol https --web
```
```powershell
gh auth setup-git
```

Set your name and email for commits (the same as on your other machine):

```powershell
git config --global user.name "<your name>"
```
```powershell
git config --global user.email "<your email>"
```

**Step 3. Clone the kit**

The folder that holds the kit becomes `SHORTS_HOME`, the home of all your channels. The default is
`D:\Ai Content Creation`. Another drive or folder is fine (no D: drive? use `C:\Ai Content Creation`).

```powershell
gh repo clone manikkDev/shorts-kit "D:\Ai Content Creation\shorts-kit"
```
```powershell
cd "D:\Ai Content Creation\shorts-kit"
```

**Step 4. See the plan** (changes nothing)

```powershell
powershell -ExecutionPolicy Bypass -File setup\install.ps1 --dry-run --yes
```

**Step 5. Install** (asks before each install; add `--yes` to answer yes to everything)

```powershell
powershell -ExecutionPolicy Bypass -File setup\install.ps1
```

`install.ps1` finds Python 3.11+ (or installs Python 3.13 with winget), then runs `setup\kit.py install`.
If it says "Python was installed but is not found yet", open a new PowerShell and run it again.

**Step 6.** Do section 6 (the steps only you can do), then section 7 (checks).

---

## 4. Set up a Mac

Open **Terminal** (Cmd+Space > type "Terminal" > Enter). The full guide with every detail is `setup/MAC.md`;
this is the short version.

**Part A. Four things by hand**

1. Command Line Tools (gives git). Click "Install" in the window that opens, and wait:
   ```zsh
   xcode-select --install
   ```
2. Homebrew (asks for your Mac password once):
   ```zsh
   /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
   ```
   ```zsh
   echo 'eval "$(/opt/homebrew/bin/brew shellenv)"' >> ~/.zprofile && eval "$(/opt/homebrew/bin/brew shellenv)"
   ```
3. GitHub CLI and sign-in (a browser opens; type the code it shows):
   ```zsh
   brew install gh
   ```
   ```zsh
   gh auth login --hostname github.com --git-protocol https --web && gh auth setup-git
   ```
   ```zsh
   git config --global user.name "<your name>" && git config --global user.email "<your email>"
   ```
4. Clone the kit. Use `~/ShortsStudio`, **never** Documents or Desktop (iCloud may sync those and break things):
   ```zsh
   mkdir -p ~/ShortsStudio && gh repo clone manikkDev/shorts-kit ~/ShortsStudio/shorts-kit
   ```

**Part B. The installer**

```zsh
cd ~/ShortsStudio/shorts-kit
```
```zsh
bash setup/install.sh --dry-run --yes
```
```zsh
bash setup/install.sh
```

The first line shows the plan and changes nothing. The second installs and asks before each step (`--yes` skips
the questions). `install.sh` installs Homebrew's Python 3.13 if needed, then runs `setup/kit.py install`.

**Part C.** Do section 6, then section 7. Then quit the Claude app with **Cmd+Q** and reopen it.

---

## 5. What the installer does, step by step

`kit.py install` runs these steps in this order. Each one checks first and does only what is missing, so running
it again is always safe. Pick steps with `--only a,b` or `--skip a,b`.

| # | Step | Windows | Mac |
|---|---|---|---|
| 1 | `tools` | winget: Git, GitHub CLI, Node.js LTS, uv, FFmpeg; sets `git core.longpaths` | Homebrew: git, gh, python@3.13, node@22, uv, ffmpeg |
| 2 | `claude` | Claude Code CLI into `~\.local\bin` | same, `~/.local/bin` (the app does not put one on PATH) |
| 3 | `venvs` | Python environments in `SHORTS_AI_HOME\venvs`: **whisper** (CUDA build with an NVIDIA GPU, else CPU), **audio** | **whisper** (CPU, int8), **audio** |
| 4 | `models` | only with `--with-optional`: Kokoro voice model, Whisper model pre-download | same |
| 5 | `remotion` | `npm ci` in `template/remotion` (Remotion 4.0.547; warms the npm cache) and the headless browser | same (arm64 browser) |
| 6 | `fonts` | the kit's fonts for this user (`%LOCALAPPDATA%\Microsoft\Windows\Fonts`) | `~/Library/Fonts` |
| 7 | `premiere` | if Premiere is installed: the MCP bridge extension (pinned 1.31.0) and its doctor | same, plus the CEP debug setting |
| 8 | `link` | links every kit skill into `~\.claude\skills`, and `claude/agents` into each channel's `.claude\agents` | symlinks, same places |
| 9 | `local-md` | writes each skill's `LOCAL.md` (this machine's paths; never committed) | same |
| 10 | `claude-md` | adds the kit's block to `~\.claude\CLAUDE.md` (other blocks, e.g. the Roblox kit's, are left alone) | same |
| 11 | `settings` | adds missing keys to `~\.claude\settings.json` (never overwrites yours) | same |
| 12 | `plugins` | the ponytail plugin (CLI); account plugins only with `--with-optional` | same |
| 13 | `mcp` | registers `premiere-pro` at user scope (every channel folder sees it) | same, with the absolute `npx` path |
| 14 | `env` | user environment variables `SHORTS_KIT`, `SHORTS_HOME`, `SHORTS_AI_HOME` | a block in `~/.zprofile` (PATH, `SHORTS_*`, keys from the Keychain) |

Then it runs the doctor and prints the list of steps only you can do.

**Extras:** `--with-optional` adds the `tts` environment (Kokoro voice for coding shorts), the `earshot`
environment (SFX measurement), model pre-downloads, account plugins through the CLI and the optional
ffmpeg-skill MCP. Ask the owner first: these are downloads.

**Flags:** `--dry-run` (show, change nothing), `--yes` (no questions), `--only`, `--skip`, `--replace` (back up
and replace a real skill folder that is in the way of a link), `--as-platform darwin` (with `--dry-run`: show
the Mac plan from a Windows machine). Flags work before or after the command.

---

## 6. The steps only you can do

Once per machine. The installer prints this list at the end too.

1. **Claude.** Sign in to the Claude app. Then open a terminal, run `claude`, sign in with the same account,
   and type `/exit`.
2. **Connectors.** Claude app > Settings > Connectors. Connect **ElevenLabs**, **Buffer** and **Higgsfield**
   (optional: Canva, Google Drive). Connectors belong to your Claude account, so on a second machine they are
   often already there: just check.
3. **Account plugins.** Claude app > Customize > Plugins: check that superpowers and frontend-design are on.
4. **Keys** (section 14). At least the ElevenLabs key (recommended):
   - Windows: `powershell -ExecutionPolicy Bypass -File setup\secrets\set-secret.ps1 -Name ELEVENLABS_API_KEY`
   - Mac: `setup/secrets/set-secret.sh ELEVENLABS_API_KEY`
   You paste the key into a hidden prompt. It is checked online and never shown, logged or saved in a file.
5. **Premiere Pro** (optional). Install it with Creative Cloud and sign in. Close Premiere, then run
   `python setup/kit.py install --only premiere,mcp` (Mac: `python3`). Open Premiere > Window > Extensions >
   MCP Bridge once.
6. **Buffer** (web). Your YouTube channel and Instagram business account are connected to your Buffer
   organisation.
7. **ElevenLabs.** A paid plan before any voice that will be posted (free-plan audio is not for commercial use).
8. **Restart Claude.** Quit the app completely (Windows: right-click the tray icon > Quit; Mac: **Cmd+Q**) and
   reopen it. New environment variables, keys and MCP servers load only when the app starts.

---

## 7. Check that it worked

1. The doctor shows **0 FAIL**:
   - Windows: `python setup\kit.py doctor`
   - Mac: `python3 setup/kit.py doctor`
   A WARN for a key you chose not to set is fine.
2. The status line: `python setup/kit.py status` shows the version, 0 uncommitted edits, links like `28/28`.
3. In a new Claude session (started after the restart), ask: "load the shorts-kit skill and tell me the house
   numbers for captions". It should answer from `house-numbers.md` (Inter 800, 72 px, centred at y 1150).
4. The agent runs `session_connectors_status`: ElevenLabs, Buffer, Higgsfield say "connected".
5. Premiere (if installed): with Premiere open, ask the agent to run `verify_premiere_connection`.
6. Audio tools: `<SHORTS_AI_HOME>/venvs/audio/Scripts/python.exe -I tools/mix_qa.py selftest` prints
   `selftest OK` (Mac: `.../venvs/audio/bin/python`).

---

## 8. Channels: make one, or bring one to a new machine

A **channel** is a folder in `SHORTS_HOME` with a `CHANNEL.md` in it, for example
`D:\Ai Content Creation\Swertz Decoded`. It holds that channel's settings (`CHANNEL.md`, `brand.json`,
`voice.json`, `posting.json`, `queue.json`), its own Remotion project (`remotion/`) and one folder per short
(`videos/<date>-<slug>/`).

**Important: a channel is its own git repo, and it is NOT inside this kit.** Cloning the kit on a new machine
does not bring your channels. Video files are never in git (too big).

**Make a new channel**

```powershell
python setup/kit.py new-channel "My Channel"
```

Then, with the agent: fill `CHANNEL.md`, `brand.json`, `voice.json`, `posting.json` (Buffer and ElevenLabs ids
come from the connectors, read-only), and run `npm ci` in the channel's `remotion/` folder.

**Bring an existing channel to another machine** (pick one)

- **A. Through GitHub (recommended).** On the old machine, the owner OKs a private repo for the channel, then
  in the channel folder: `gh repo create <owner>/<channel-slug> --private --source . --push`. On the new machine,
  clone it into `SHORTS_HOME`, then run `python setup/kit.py link` (links the agents) and `npm ci` in its
  `remotion/`. Media (renders, voice takes) do not travel this way: copy the ones you still need by hand.
- **B. Copy the folder** (USB drive or cloud drive) into `SHORTS_HOME`, skipping `remotion/node_modules` and
  `remotion/out`. Then `kit.py link` and `npm ci` as above.

**Swertz Decoded right now (2026-12):** the channel folder is `D:\Ai Content Creation\Swertz Decoded` (local git,
no remote yet). The three posted shorts, the live posting queue and the media hosting still live in the older
folder `D:\Adobe Pr Exports\Ai Edits` on the Windows PC (see `posting.json` `_live`). Posting therefore runs
only on that PC until the first short made in the new folder is approved and the posting task is switched.

---

## 9. Every day

- **Make a short:** open the channel folder, start Claude there and say what you want ("next Decoded short",
  "three topic ideas"). The `shorts-kit` skill routes the work through the gated workflow:
  topic > script and hook > music > voice > downloads > plan > style frames > build > your "Approve" > posting.
  Nothing passes a gate without your OK.
- **Post:** only after "approve" for that exact file. The approved short goes into the channel's `queue.json`;
  the daily top-up task schedules it in Buffer.
- **A lesson learned:** the agent writes it into `claude/skills/shorts-kit/INBOX.md` the same day.
- **Something wrong?** `python setup/kit.py doctor` lists every piece as ok / WARN / FAIL with the fix.

---

## 10. Two machines: keeping them in step

- After the kit changed on one machine, commit and push it there (`git push` in the kit folder, only when the
  owner says). On the other machine: `python setup/kit.py sync` (pull, relink, refresh, quick check). `sync` stops if that
  machine has uncommitted kit edits: commit (and push) them first, so nothing is lost.
- `python setup/kit.py status` shows commits to push or pull and uncommitted edits.
- **Only ONE machine runs the daily posting task.** Scheduled tasks live in each machine's Claude app, not in
  the kit. Two machines running it would schedule the same video twice. To move posting to another machine:
  pause the task on the old one first, then create it on the new one from `claude/scheduled-tasks/daily-topup.md`
  (the agent fills the placeholders from the channel's `posting.json`).
- Keys are per machine (environment variables or Keychain). Set them again on each machine (section 14).

---

## 11. Commands

All are `python setup/kit.py <command>` (Mac: `python3`). Add `--dry-run` to see without doing.

| Command | What it does |
|---|---|
| `install` | Everything in section 5. `--only a,b` / `--skip a,b` pick steps; `--with-optional` adds the extras. |
| `doctor` | Checks every piece; each FAIL says its fix. `--ci`: report only, always exits 0. |
| `status` | Version, uncommitted kit edits, commits to push or pull, links, channels. |
| `sync` | Pull the kit, relink, refresh LOCAL.md and the CLAUDE.md block, quick doctor. Stops if the kit has uncommitted edits: commit them first. |
| `link` / `unlink` | Link the kit's skills into `~/.claude/skills` and its agents into each channel (or turn the links back into copies). `--replace` backs up a real folder in the way. |
| `local-md` | Rewrite each skill's `LOCAL.md` for this machine (`--force` replaces). |
| `secrets status` / `secrets check [NAME]` | Which keys are set, and whether they work (online check). Never shows a value. |
| `new-channel "<Name>" [--slug s]` | A channel folder in `SHORTS_HOME` from the templates, with `git init` and linked agents. |
| `fonts` | Install the kit's fonts for this user (Premiere needs OS fonts). |

The kit's own tools (run them with the venv pythons listed in `claude/skills/shorts-kit/LOCAL.md`):

| Tool | Venv | What it does |
|---|---|---|
| `tools/transcribe.py` | whisper | word-timed transcript of a voice take (`--device auto`) |
| `tools/words_ts.py` | none (stdlib) | transcript to the `words.ts` file Remotion reads |
| `tools/voice_qa.py` | audio | voice gate: `pre` on the script (free), `post` on the take |
| `tools/voice_edit.py` | audio | trim, replace and re-time lines in a take |
| `tools/el_tts.py` | none (stdlib) | direct ElevenLabs take with word times (`--dry-run` shows the cost) |
| `tools/sfx_stem.py` | audio | builds the SFX stem from a cue list |
| `tools/mix_qa.py` | audio | mix checks: music and SFX under the voice, tails, loudness, true peak |
| `tools/asset_hunt.py` | audio | searches free-licence image, video and sound sources |
| `tools/host_media.py` | none | uploads a render to the hosting repo for Buffer; prunes after posting |
| `tools/safe_run.py` | any (stdlib) | runs a heavy job and stops it before RAM runs out |
| `tools/render_chunks.py` | any (stdlib) | renders a Remotion composition in chunks (safe on 16 GB) |
| `tools/stills.py`, `review_kit.py`, `tile.py` | audio | stills, contact sheets and review boards |

---

## 12. What is inside

```
README.md            this file
CLAUDE.md            rules for an agent working INSIDE the kit repo
NOTICE.md            third-party sources and licences
VERSION, CHANGELOG.md
claude/
  skills/            shorts-kit (router + playbooks: load it first) and 27 vendored skills
                     (Remotion, motion design, three.js, ffmpeg, sound effects, storytelling hooks);
                     sources and commits in setup/skills.lock.json
    shorts-kit/
      SKILL.md       the router: start-of-session steps, top rules, which playbook for which job
      references/    house-numbers.md (every number, one place), workflow.md (stages + gates),
                     owner-taste.md, ideas-strategy.md, script-hooks.md, voice.md, assets.md,
                     art-direction.md, motion-craft.md, captions.md, sound.md, build-render.md,
                     review.md, posting-analytics.md
      INBOX.md       new lessons, folded into the playbooks later
      BACKLOG.md     known to-dos for the kit
  agents/            shorts-critic (independent review on Opus); linked into each channel
  scheduled-tasks/   daily-topup.md: the posting task template (placeholders only, no real ids)
  CLAUDE.global.md   the block kit.py puts in ~/.claude/CLAUDE.md
  settings.json      Claude Code preferences merged into every machine (missing keys only)
tools/               the kit's own Python tools (table in section 11)
template/
  channel/           what every new channel starts with (CHANNEL.md, json files, videos/_short/)
  remotion/          the Remotion project: motion kit, camera, captions A-D, motion blur, grain
assets/fonts/        OFL fonts installed per user
setup/
  kit.py             the installer and checker (Python standard library only, 3.9+)
  install.ps1        Windows entry point (finds or installs Python, then kit.py install)
  install.sh         Mac entry point (Command Line Tools, Homebrew, Python, then kit.py install)
  manifest.json      every pinned version: tools, venvs, Remotion, Premiere, MCP, plugins, connectors, keys
  requirements/      pinned Python packages per venv (whisper-cuda, whisper-cpu, audio, tts, earshot)
  secrets/           set-secret.ps1 / set-secret.sh (hidden prompt, validated, never shown)
  local/             the LOCAL.md template
  MAC.md             the full Mac guide
research/            the evidence behind the playbooks (01-07)
.github/workflows/   setup-test: dry-run install + doctor on clean Windows and Mac runners
                     (manual only: GitHub > Actions > setup-test > Run workflow; Mac minutes cost 10x)
```

---

## 13. Where things go on a machine

| Env var | Meaning | Windows default | Mac default |
|---|---|---|---|
| `SHORTS_KIT` | this repo | `D:\Ai Content Creation\shorts-kit` | `~/ShortsStudio/shorts-kit` |
| `SHORTS_HOME` | channels root (the kit's parent folder) | `D:\Ai Content Creation` | `~/ShortsStudio` |
| `SHORTS_AI_HOME` | venvs, models, caches, backups (never in git) | `%SHORTS_HOME%\_shorts-ai` | `~/ShortsStudio/_shorts-ai` |

| What | Windows | Mac |
|---|---|---|
| Python venvs | `_shorts-ai\venvs\<name>\Scripts\python.exe` | `_shorts-ai/venvs/<name>/bin/python` |
| Linked skills | `%USERPROFILE%\.claude\skills\<name>` (junctions) | `~/.claude/skills/<name>` (symlinks) |
| Keys | user environment variables | login Keychain, items `shorts-kit.<NAME>` |
| Fonts | `%LOCALAPPDATA%\Microsoft\Windows\Fonts` | `~/Library/Fonts` |
| Premiere bridge | `%APPDATA%\Adobe\CEP\extensions\MCPBridgeCEP` | `~/Library/Application Support/Adobe/CEP/extensions/MCPBridgeCEP` |
| Python command | `python` | `python3` |

---

## 14. Keys and secrets

Keys never go in this repo, in a channel folder, in chat or on a command line. Each one is typed by the owner
into a hidden prompt, checked online, and stored per machine.

| Key | Needed? | Used by |
|---|---|---|
| `ELEVENLABS_API_KEY` | recommended | `tools/el_tts.py` (direct takes with a fixed seed and word times). The ElevenLabs connector covers chat use without it. |
| `PEXELS_API_KEY` | optional | `asset_hunt.py`: Pexels photos and video |
| `PIXABAY_API_KEY` | optional | `asset_hunt.py`: Pixabay images, video, music, SFX |
| `FREESOUND_API_KEY` | optional | `asset_hunt.py`: Freesound SFX |
| `SMITHSONIAN_API_KEY` | optional | `asset_hunt.py`: Smithsonian Open Access (CC0) images |
| `HF_TOKEN` | optional | gated Hugging Face models only (Whisper needs none) |

- Set: Windows `powershell -ExecutionPolicy Bypass -File setup\secrets\set-secret.ps1 -Name <KEY>`;
  Mac `setup/secrets/set-secret.sh <KEY>`.
- Remove: add `-Remove` (Windows) or use `--remove <KEY>` (Mac).
- Check: `python setup/kit.py secrets status` (set or not) and `secrets check <KEY>` (works or not).
- After setting a key, restart the Claude app.

---

## 15. Troubleshooting

| Problem | Fix |
|---|---|
| `winget` not found (Windows) | Install "App Installer" from the Microsoft Store, open a new PowerShell. |
| `python` opens the Microsoft Store (Windows) | `install.ps1` handles it (installs Python 3.13). Or install Python 3.13 from python.org, new PowerShell. |
| "Python was installed but is not found yet" | Open a new terminal and run the installer again. |
| `brew: command not found` (Mac) | `eval "$(/opt/homebrew/bin/brew shellenv)"`, then a new Terminal window. |
| `SHORTS_KIT` is empty | Windows: restart the Claude app (and terminals). Mac: `grep -c '>>> shorts-kit' ~/.zprofile` must print 1; else `kit.py install --only env`, new window. |
| A skill is missing in Claude | `python setup/kit.py link` (add `--replace` if a real folder is in the way; it is backed up), then restart the app. |
| `premiere-pro` MCP does not start | Close Premiere, `kit.py install --only premiere,mcp`; `kit.py doctor` must show the bridge at the pinned version. |
| A venv is broken | Delete `_shorts-ai/venvs/<name>`, then `kit.py install --only venvs`. |
| `externally-managed-environment` (Mac pip) | Never pip into Homebrew's Python; tools run with the venv pythons in `LOCAL.md`. |
| Renders run out of memory | Use `tools/render_chunks.py` and `tools/safe_run.py`; never two heavy jobs at once. |
| Paths too long in `node_modules` (Windows) | `git config --global core.longpaths true` (the `tools` step sets it). |
| The app does not see a key, PATH or MCP | Quit the app completely and reopen it; start a new session. |
| Connector shows "needs auth" | Claude app > Settings > Connectors > reconnect it. |

---

## 16. Rules that never change

- Nothing is downloaded, installed, posted, scheduled or paid for (ElevenLabs credits) without the owner's OK.
  Posting needs "approve" for that exact video.
- Never print, log or pass a key on a command line. Check presence only.
- Never move, rename, overwrite or delete the owner's original files; work on copies.
- Heavy jobs go through `tools/safe_run.py`; never two at once.
- Numbers come from `house-numbers.md` only; a channel's `CHANNEL.md` Overrides section may change them for
  that channel.
- A lesson that helps any channel goes into the kit (`INBOX.md`) the same day, never only into one channel.
