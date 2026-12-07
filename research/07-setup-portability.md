# 07. Setup portability: inventory and setup design

Research for `shorts-kit`, taken 2026-12-07 on the Windows video PC. Part 1 lists what that PC actually uses
today. Part 2 is the setup design, adapted from `D:\Roblox Studio Games\roblox-gamekit` (studied:
`setup/kit.py` (1,600 lines, stdlib only), `install.ps1`, `install.sh`, `manifest.json`, `assets.lock.json`,
`requirements.txt`, `secrets/set-secret.*`, `MAC.md`, `claude/CLAUDE.global.md`, `claude/settings.json`,
`template/`, `.github/workflows/setup-test.yml`).

Full raw data, with the pip freeze of each venv and no secret values: `07-inventory.json` (next to this file).
Scratch freezes: `%USERPROFILE%\AppData\Local\Temp\claude\s\989103884135\scratchpad\setup\freeze-*.txt`.

---

## Part 1. Inventory (what the PC uses for video today)

### 1.1 Machine and base tools

| Item | Value | How it got there | Fresh-machine route |
|---|---|---|---|
| OS | Windows 11 Pro 10.0.26300, 16 GB RAM | | |
| GPU | RTX 3060 12 GB, driver 621.24 | | CUDA 12.8 comes from the torch `cu128` wheels in the venv. No system CUDA toolkit is needed. The driver must support CUDA 12.8 (driver 570 or newer). |
| Python | 3.13.12, user install (`%LOCALAPPDATA%\Programs\Python\Python313`) plus the `py` launcher | python.org/winget | `winget Python.Python.3.13` / `brew python@3.13`, or `uv python install 3.13` |
| Node / npm | 22.22.2 / 10.9.7 | winget | `OpenJS.NodeJS.LTS` / `brew node@22` |
| ffmpeg | 9.0.2 full_build (gyan.dev), in `WinGet\Links` | `winget Gyan.FFmpeg` | `Gyan.FFmpeg` / `brew ffmpeg` |
| git / gh | 2.53.0 / 2.106.1 (gh logged in) | winget | `Git.Git`, `GitHub.cli` / `brew git gh` |
| uv | 0.12.3 | winget | `astral-sh.uv` / `brew uv` |
| Claude Code CLI | 2.1.323 (the desktop app bundles 2.1.335) | official installer | `irm https://claude.ai/install.ps1 \| iex` / `curl -fsSL https://claude.ai/install.sh \| bash` |
| npm globals | `omniroute@3.8.54` (from the Roblox kit, not video) | | |
| Adobe | Premiere Pro 2020/2023/2026, After Effects 2020, Media Encoder 2020 | Creative Cloud | Manual (needs a Creative Cloud sign-in) |

Every base tool above is already in the Roblox kit's manifest, under the same winget and brew ids. The two
kits share them. Each kit checks before it installs, so running both is safe.

### 1.2 Skills

**Where they live:** `D:\Adobe Pr Exports\Ai Edits\.claude\skills\`. These are 50 project skills, stored as
real folders (not links). Most third-party ones were installed with `npx skills add` and are pinned in
`Ai Edits\skills-lock.json` (format v2: source repo, commit and hash per skill). Some were copied by hand.
`~/.claude/skills` holds no video skills. It has `graphify` (a real folder) and 12 `roblox-*` **directory
junctions** into the Roblox kit, and `~/.claude/agents` is a junction to the Roblox kit's `claude/agents`. That
junction mechanism is the one shorts-kit reuses (see 2.6).

| Group | Skills | Source (commit) | Licence | Size | Scripts/assets |
|---|---|---|---|---|---|
| Remotion official (15) | remotion-best-practices, -captions, -create, -docs, -elements, -interactivity, -license, -maps, -markup, -multimedia, -render, -saas, -studio, -upgrade | `remotion-dev/skills` @a3f4098a2a | Remotion's own (see remotion-license) | 6–733 KB each, ~1.5 MB total | best-practices 10 scripts, maps 5, markup 5 |
| iart-ai motion design (10) | after-effects, animation-principles, beat-sync-editing, color-motion, logo-animation, motion-art-direction, motion-background, remotion-video, shot-composition | `iart-ai/motion-design-skills` @b85e50c4ce | README only (check upstream) | 20–72 KB | text only |
| iart-ai others (4) | kinetic-typography (`iart-ai/kinetic-typography-skills` @2b79c81230), lower-thirds (`iart-ai/lower-thirds-skills` @58d3623da9), audiogram + youtube-intro-outro (`iart-ai/youtube-video-skills` @7838388571) | as listed | README only | 16–44 KB | lower-thirds 1 script |
| the Remotion motion-graphics pack (4) | motion-graphics, cinematic-camera, terminal-inserts, article-highlights | `Liamrjohnston/remotion-motion-graphics-skill` @b860c7921f | none in folder (check upstream) | 15.4 MB / 8 KB / 4.0 MB / 1.9 MB | motion-graphics: 15 assets + 1 script; the others hold images. **motion-graphics SKILL.md description was edited locally.** |
| Three.js (13) | threejs-animation, -asset-pipeline, -fundamentals, -geometry, -interaction, -lighting, -loaders, -materials, -performance, -postprocessing, -react-three-fiber, -shaders, -textures | `CloudAI-X/threejs-skills` (from LICENSE; installed 2026-12-05) | MIT | 24–36 KB | text only |
| ffmpeg-skill | ffmpeg-skill | `kajisho5/ffmpeg-skill` v4.40.8 | MIT | 20 MB (16 MB is `docs/` demo media, not needed at runtime) | 68 Python scripts. Has an MCP server, `mcp/server.py`, that is **not registered** |
| sound-effects | sound-effects | `Barty-Bart/motion-graphics` (`npx skills add`) | MIT code, CC0 sounds. Mixkit sounds are fetched at runtime and not redistributable | 2.7 MB | 2 scripts. It builds its own librosa venv. Needs ffmpeg and Python 3.10+ |
| storytelling-hooks | storytelling-hooks | `yaxeen/storytelling-skills` (copied by hand 2026-12-05, SOURCE.txt) | MIT | 25 KB | text only |
| pixelfx | pixelfx | `patch-gg/pixelfx` | MIT | 12 KB | SKILL.md only (Node 18+ when used) |
| **Own** | decoded-shorts | the owner (Swertz Decoded playbook) | owner | 12 KB | text. Points at `channel-system/decoded/research/` and `tools/` |

Also relevant but not a skill: `%USERPROFILE%\Downloads\motion-reel-kit\motion-reel-kit`, a third-party kit
whose ideas `tools/review_kit.py` copies. Keep it as a reference only.

### 1.3 Plugins and marketplaces

| Plugin | How installed | Video use | Kit action |
|---|---|---|---|
| `ponytail@ponytail` 5.3.3 (marketplace `DietrichGebert/ponytail`) | CLI, user scope (`installed_plugins.json`, `known_marketplaces.json`, plus `extraKnownMarketplaces` and `enabledPlugins` in `~/.claude/settings.json`) | always-on workflow | Install with the CLI (same as the Roblox kit) |
| superpowers (`obra/superpowers`) | Claude account, desktop plugin directory | yes (plans, verification) | Comes with the account. Optional CLI install, see 2.8 |
| frontend-design (`anthropics/claude-plugins-official`) | account | yes (visual taste for frames) | Comes with the account. Optional CLI install |
| engineering, feature-dev, code-simplifier, claude-code-setup, github, vercel, render, roblox-dev | account | no or marginal | Not in the kit |
| humanizer, episode-to-content-pack | account, "My Uploads" | possibly (captions/copy) | Comes with the account. List in the manual checks |

Directory and uploaded plugins live in the desktop app's data under UUID names
(`%LOCALAPPDATA%\Claude-Data\...\plugin-list\*\plugins.json`), not in `~/.claude/plugins`. A machine signed in
to the same account gets them by itself. `kit.py` cannot reliably check them, so the doctor lists them as
"check in the app".

### 1.4 MCP servers

| Server | Kind | Config today | Video | Fresh-machine route |
|---|---|---|---|---|
| **premiere-pro** | local stdio | **project scope**: `Ai Edits\.mcp.json` → `npx -y premiere-pro-mcp@1.31.0` (`leancoderkavy/premiere-pro-mcp`, MIT). 451 tools connected | yes | `claude mcp add -s user premiere-pro -- npx -y premiere-pro-mcp@<pin>`, plus the Premiere connector: `npx -y premiere-pro-mcp@<pin> --install-cep` (writes `MCPBridgeCEP` to `%APPDATA%\Adobe\CEP\extensions`, or `~/Library/Application Support/Adobe/CEP/extensions` on a Mac), then `--doctor`. **The installed bridge is 1.25.0 but the server pin is 1.31.0: version skew.** PlayerDebugMode=1 is already set for CSXS.4–22. |
| blender | local stdio, user | `cmd /c uvx mcp-for-blender@2.2.7` (env `DISABLE_TELEMETRY`) | optional 3D | owned by the Roblox kit. shorts-kit must not register it a second time |
| Roblox_Studio, omniroute | local stdio, user | | no (Roblox captures only) | Roblox kit |
| ffmpeg-skill MCP | available, not registered | `claude/skills/ffmpeg-skill/mcp/server.py` | optional | off by default (the skill runs its scripts directly) |
| **Elevenlabs MCP** | claude.ai connector | OAuth in the account | **yes: voice** (`creative_generate_speech`, SFX, voice design) | MANUAL: the owner clicks Connect |
| **Buffer** | claude.ai connector | | **yes: posting** (YT Shorts + IG Reels) | MANUAL |
| **Higgsfield** | claude.ai connector | | yes: image/video generation, SFX search | MANUAL |
| Canva, Google Drive | claude.ai connectors | | optional (covers, sharing) | MANUAL, optional |
| github, Google Calendar/Docs, Claude Docs, Vercel, Render | connectors | | no or marginal | not in the kit |
| claude-artifacts, scheduled-tasks, Claude_Browser, computer-use, claude-in-chrome | built into the desktop app | | scheduled-tasks: **yes** (daily Buffer top-up) | nothing to install. The tasks themselves are recreated (2.10) |

`%APPDATA%\Claude\claude_desktop_config.json` does not exist (MSIX install). The real file is
`%LOCALAPPDATA%\Claude-Data\claude_pzs8sxrjxfjjc\claude_desktop_config.json`, and it has **no** `mcpServers`.
Every local server comes from `~/.claude.json` (user) or a `.mcp.json` (project). The kit uses only the CLI
(`claude mcp add -s user`), never by-hand edits of either file.

### 1.5 Python venvs and own tools (`Ai Edits\tools\`)

| Venv | Python | Size | Key packages | Used by |
|---|---|---|---|---|
| whisperx-venv | 3.13.12 | **8.0 GB** | faster-whisper 1.2.1, ctranslate2 4.9.1, torch/torchaudio 2.8.0+cu128, whisperx 3.8.6, pyannote-audio 4.1.1, transformers 4.57.6, numpy 2.5.4 (102 packages) | `transcribe.py` (faster-whisper large-v3-turbo, `device="cuda"`, `int8_float16`, word timestamps), `voice_qa.py` (needs only numpy), `words_ts.py` |
| audio-venv | 3.13.12 | 413 MB | librosa 1.0.1, soundfile 0.14.0, scipy 1.18.1, numpy 2.5.5 | `sfx_stem.py` |
| kokoro-venv | 3.13.12 | 154 MB | kokoro-onnx 0.6.1, onnxruntime 1.32.0, phonemizer 3.6.0, espeakng-loader 0.2.4 | `tts_kokoro.py` (CPU. Coding-shorts voice `am_michael`) |

Model files:
- `tools/kokoro/kokoro-v1.0.onnx`: 325,532,387 bytes, sha256 `7d5df8ec…36a6c5`.
- `tools/kokoro/voices-v1.0.bin`: 28,214,398 bytes, sha256 `bca610b8…1fbf7d`.
- Upstream for both: the `thewh1teagle/kokoro-onnx` release `model-files-v1.0` (confirm the URL when building).
- `mobiuslabsgmbh/faster-whisper-large-v3-turbo`: 1.6 GB in `~/.cache/huggingface/hub`, downloaded on first run.

Own scripts:

| Language | Scripts |
|---|---|
| Python | transcribe.py, voice_qa.py, voice_edit.py, words_ts.py, tts_kokoro.py, sfx_stem.py, review_kit.py, tile.py, grey_keep_object.py |
| PowerShell (Windows only) | safe-run.ps1 (RAM guard: refuses below N GB free, low priority, stops the job below M GB), render-chunks.ps1, stills.ps1, zone-build.ps1, zone-patch.ps1, decoded_host.ps1 (pushes the mp4 to a public GitHub repo so Buffer can fetch it by URL, then prunes it) |

Hosting: `tools/decoded-media` is a clone of a public `<owner>/swertz-decoded-media` repo and uses gh auth.

### 1.6 Remotion project (`channel-system\remotion`)

- **Remotion version:** 4.0.547. The `remotion` and `@remotion/*` packages (cli, effects, google-fonts, noise,
  paths, three, eslint-config-flat) are all pinned to it.
- **Other dependencies:**
  - react / react-dom 19.3.1
  - three 0.187.0, @react-three/fiber 9.8.2, postprocessing 3.2.2, rapier 2.2.0
  - zod 4.6.7, flubber, opentype.js
  - lucide-react 1.82.0, @phosphor-icons/react
  - @fontsource/unbounded 5.3.0
  - TypeScript 5.9.3, eslint 10.15.0
- **Node engines:** `^20.19 || ^22.13 || >=24`. A `package-lock.json` exists, so `npm ci` gives a reproducible
  install.
- **`remotion.config.ts`:** `setRspack(true)` and `setChromiumOpenGlRenderer('angle')` (GPU WebGL on Windows).
- **Browser:** chrome-headless-shell sits under `node_modules/.remotion`. On a fresh machine it is fetched by
  `npx remotion browser ensure`.
- **Fonts:**
  - Loaded from Google at render time through `@remotion/google-fonts`: Inter (captions, weight 800), Geist,
    GeistMono, JetBrainsMono, Unbounded, SpaceGrotesk, InstrumentSerif, DelaGothicOne, LilitaOne,
    Montserrat, Nunito, Roboto.
  - Local copies in `channel-system/assets/fonts`: Geist, GeistMono and Unbounded variable TTFs, with their OFL
    licences.
  - OS user fonts installed today: InstrumentSerif and Montserrat. Premiere needs fonts installed in the OS.
- **Channel assets (`channel-system/assets`):**
  - downloads: 25 MB
  - fonts: 1.2 MB
  - icons: 3.3 MB (lucide-static 1.82.0, ISC)
  - logos: 1.4 MB
  - sfx: 2.6 MB, self-made with `remotion/scripts/gen-sfx.mjs`

### 1.7 Keys and environment variables (names only)

- **No video key env var is set.** There is no ELEVENLABS_*, BUFFER_*, HIGGSFIELD_* or OPENAI_* variable.
  ElevenLabs, Buffer and Higgsfield are used only through claude.ai connectors (OAuth in the app), and the
  own scripts read no key variables.
- User env names present, all from the Roblox kit: BLENDER, CF_ACCOUNT_ID, CF_API_TOKEN, HF_TOKEN, KILN_HOME,
  ROBLOX_AI_HOME, ROBLOX_API_KEY, ROBLOX_GAMEKIT, ROBLOX_GAMES_HOME, ROBLOX_USER_ID, ROBLOX_VFX_LIB.
- GitHub auth is gh's own credential store.

### 1.8 Scheduled task

`~/.claude/scheduled-tasks/decoded-daily-topup/SKILL.md` runs daily at 05:00 IST:
1. Prunes hosted videos that have been sent.
2. Schedules approved queue items into Buffer.

It uses the Buffer connector, `decoded_host.ps1` and `channel-system/decoded-queue.json`. **Inconsistency:** the
task prompt still says to set `firstComment` on Instagram, but `DECODED-POSTING.md` says never to send it (the
free plan rejects it). Fix this in the kit template.

### 1.9 Portability problems found

1. `transcribe.py` hard-codes `device="cuda"`. Macs have no CUDA.
2. All orchestration is PowerShell (`safe-run`, `render-chunks`, `stills`, `zone-build`, `decoded_host`).
3. The whisperx venv is 8 GB, but the pipeline only needs faster-whisper. whisperx and pyannote are unused by
   our scripts.
4. Skills were changed after install (motion-graphics description), so a blind re-download would lose edits.
5. The premiere-pro server pin (1.31.0) and the bridge (1.25.0) differ.
6. Absolute `D:\Adobe Pr Exports\Ai Edits\...` paths appear in skills (decoded-shorts) and the scheduled task.
7. Remotion fonts load from Google at render time, so an offline render fails.
8. Channel facts (Buffer ids, voice id, palette) are spread across markdown files, not kept in one config.

---

## Part 2. Setup design for shorts-kit

### 2.1 Goal and the one-line bootstrap

The owner gives an agent the repo link on a fresh Mac or Windows laptop. The agent then:

1. Checks `gh auth status`. If gh is not signed in, it asks the owner to run `gh auth login`. The agent never
   handles the sign-in itself.
2. Clones the kit into the shorts home (`D:\Ai Content Creation\shorts-kit` on Windows,
   `~/ShortsStudio/shorts-kit` on a Mac).
3. Runs `setup\install.ps1 --yes` (Windows) or `bash setup/install.sh --yes` (Mac).
4. Reads the doctor table and the printed **manual steps**, and walks the owner through them.

**Every step is idempotent:** it checks first and acts only on what is missing. `--dry-run` and
`--as-platform darwin` show the plan without changing anything. Nothing ever prints a secret. These are the
Roblox kit's rules, unchanged.

README gets an **"Agent: start here"** section with exactly these steps.

### 2.2 Repo layout (mirrors roblox-gamekit)

```
shorts-kit/
  README.md            human + "Agent: start here"
  CLAUDE.md            rules for agents editing the kit (short, like the Roblox one)
  NOTICE.md            third-party skills, fonts, sfx, models: source, licence, terms (Remotion licence, ElevenLabs plan, Mixkit)
  CHANGELOG.md  VERSION  .gitignore  .gitattributes (eol=lf; *.ps1/*.bat crlf; media binary)
  .github/workflows/setup-test.yml   manual: real install on macos-latest + windows-latest, then doctor --ci
  setup/
    kit.py             stdlib-only Python 3.9+, every command (2.3)
    install.ps1        find/install Python 3.13 (Store-stub safe) -> kit.py install
    install.sh         Xcode CLT -> Homebrew -> python@3.13 -> kit.py install
    manifest.json      EVERY pin: winget/brew ids, node min, venvs, models, fonts, plugins, MCP, env names, secrets, premiere pin
    requirements/      whisper-cuda.txt, whisper-cpu.txt, audio.txt, tts.txt   (pinned, from the freezes)
    skills.lock.json   per vendored skill: upstream repo, commit, path, local_edits: true/false (from skills-lock.json)
    assets.lock.json   sha256/bytes for release assets and downloaded models
    local/*.md.tmpl    per-skill LOCAL.md templates (paths to venv pythons, tools, SHORTS_HOME)
    secrets/set-secret.ps1, set-secret.sh
    MAC.md             step-by-step Mac guide with BY HAND marks (like the Roblox MAC.md)
  claude/
    CLAUDE.global.md   the block for ~/.claude/CLAUDE.md
    settings.json      merge-missing preferences
    skills/            shorts-kit (router/playbooks, loaded first) + own skills + VENDORED third-party skills
    agents/            optional worker agents (e.g. critic, captions QA) - later
    scheduled-tasks/   prompt templates (daily-topup.md) with {placeholders}
  tools/               the own tools, ported so one Python file runs on both OSes (2.11)
  template/
    channel/           new channel overlay (2.12)
    remotion/          the Remotion template project: package.json + package-lock.json pinned to 4.0.547, src/ skeleton, remotion.config.ts
  research/            the evidence (this file and its siblings)
```

**Vendoring decision:** copy the third-party skills into `claude/skills/` (about 30 MB of text and small assets
after dropping `ffmpeg-skill/docs/`), and record each one's upstream commit in `setup/skills.lock.json`.
- **Why vendor:** (a) several skills were edited locally; (b) upstream repos can vanish or change; (c) the
  Roblox kit does the same with its skills. Re-running `npx skills add` on a new machine is not reproducible.
- **Large media:** if a skill's asset folder grows past ~10 MB (motion-graphics/assets is 15 MB today), move it
  to a release asset (`skills-media.zip`, hashed in `assets.lock.json`), as the Roblox kit does with its VFX
  textures.
- **Later, optional:** a `kit.py skills upstream` command that diffs a vendored skill against its upstream commit.

### 2.3 kit.py commands

| Command | Does |
|---|---|
| `install [--yes] [--dry-run] [--only a,b] [--skip a,b] [--replace] [--with-optional] [--as-platform]` | all steps in 2.4, then doctor and the manual steps |
| `doctor [--ci]` | read-only ok / WARN / FAIL table with the fix for each row (2.9) |
| `status` | kit version, uncommitted kit edits, commits ahead/behind, links |
| `sync` | refuse if dirty → `git pull --ff-only` → link → local-md → claude-md → assets → quick doctor |
| `link [--replace]` / `unlink` | junction/symlink skills (and agents) into `~/.claude`; unlink turns links into copies |
| `local-md [--force]` | write each skill's LOCAL.md from `setup/local/*.tmpl` |
| `secrets status\|check [NAME]` | set/not set; `check` validates online; never shows a value |
| `assets build\|upload` | maintainer: pack/publish release assets, update hashes |
| `new-channel "<Name>" [--slug s]` | create `$SHORTS_HOME/<Name>/` from `template/channel` (2.12) |
| `fonts` | (also an install step) install the kit's fonts for the user |

### 2.4 Install steps (in order, per OS)

| Step | Windows | macOS (Apple Silicon) |
|---|---|---|
| `tools` | winget: Git.Git, GitHub.cli, OpenJS.NodeJS.LTS, astral-sh.uv, Gyan.FFmpeg (`--scope user --silent --accept-*`); fall back to a clear message when winget is missing | brew: git gh python@3.13 node@22 uv ffmpeg |
| `claude` | Claude Code CLI if `claude` is not found (official installer) | same (`~/.local/bin/claude`) |
| `venvs` | `uv venv --python 3.13 $SHORTS_AI_HOME/venvs/<name>` + `uv pip install -r setup/requirements/<file>`: **whisper** (whisper-cuda.txt: faster-whisper, ctranslate2, torch/torchaudio cu128 via `--index-url https://download.pytorch.org/whl/cu128`, numpy), **audio** (librosa, soundfile, scipy, numpy), **tts** (kokoro-onnx, onnxruntime, phonemizer, espeakng-loader, soundfile). Use whisper-cpu.txt when `nvidia-smi` is missing | same venvs; **whisper** uses whisper-cpu.txt (faster-whisper on CPU, `int8`). `mlx-whisper` is an optional extra (`--with-optional`) for speed |
| `models` | download Kokoro `kokoro-v1.0.onnx` + `voices-v1.0.bin` into `$SHORTS_AI_HOME/models/kokoro` from the upstream release, check sha256 from `assets.lock.json`; pre-pull faster-whisper `large-v3-turbo` with a tiny Python call (optional, 1.6 GB, ask) | same |
| `remotion` | `npm ci` in `template/remotion` once (warms the npm cache; channels then install fast), then `npx remotion browser ensure` | same; chrome-headless-shell has an arm64 build |
| `fonts` | copy kit fonts to `%LOCALAPPDATA%\Microsoft\Windows\Fonts` + `HKCU\...\Windows NT\CurrentVersion\Fonts` value `"<Family> (TrueType)" = <path>` (per-user, no admin) | copy to `~/Library/Fonts` |
| `premiere` | only if Premiere Pro is installed: `npx -y premiere-pro-mcp@<pin> --install-cep`, ensure `HKCU\Software\Adobe\CSXS.<n>\PlayerDebugMode = "1"` for the CSXS versions present, then `--doctor`. Skip with an info line otherwise | same (`defaults write com.adobe.CSXS.<n> PlayerDebugMode 1`; bridge in `~/Library/Application Support/Adobe/CEP/extensions`) |
| `link` | junctions (`_winapi.CreateJunction`, fallback `mklink /J`, no admin/Developer Mode) | symlinks |
| `assets` | fetch release assets (skills-media.zip if used) with `gh release download`, sha256 check | same |
| `local-md` | per-skill LOCAL.md (venv pythons, tools dir, SHORTS_HOME) | same |
| `claude-md` | managed block in `~/.claude/CLAUDE.md` (2.7) | same |
| `settings` | merge-missing keys from `claude/settings.json` | same |
| `plugins` | `claude plugin marketplace add` + `claude plugin install --scope user` (2.8) | same |
| `mcp` | `claude mcp add -s user ...` (2.8) | same, with absolute command paths |
| `env` | user env vars via registry + WM_SETTINGCHANGE broadcast (2.5) | managed block in `~/.zprofile` |
| (end) | doctor, then print manual steps | same |

### 2.5 Environment variables (non-secret)

| Name | Meaning | Windows default | Mac default |
|---|---|---|---|
| `SHORTS_KIT` | where the kit is cloned | `D:\Ai Content Creation\shorts-kit` | `~/ShortsStudio/shorts-kit` |
| `SHORTS_HOME` | channels root, one folder per channel | `D:\Ai Content Creation` | `~/ShortsStudio` (not Documents/Desktop: iCloud) |
| `SHORTS_AI_HOME` | machine-local: venvs, models, caches, never in git | `%SHORTS_HOME%\_shorts-ai` | `~/ShortsStudio/_shorts-ai` |

LOCAL.md files and tools resolve venv pythons from `SHORTS_AI_HOME`, e.g. `venvs/whisper/Scripts/python.exe` on
Windows or `venvs/whisper/bin/python` on a Mac. Skills and tools must contain no absolute `D:\` paths.

### 2.6 How skills are linked (editing a skill edits the kit)

This copies the Roblox kit's `link_one` exactly:
- For each `claude/skills/<name>`, `~/.claude/skills/<name>` becomes a junction (Windows) or symlink (macOS).
- If it already points to the kit: ok.
- If it is a link to somewhere else: relink.
- If it is a real folder that differs from the kit: WARN and skip. With `--replace`, back it up to
  `~/.claude/kit-backups/<stamp>/` (carry over LOCAL.md) and link.
- `unlink` turns the links back into copies.

**User scope** is the right default, because every channel folder and every session then sees the skills.
Trade-off: about 50 more skill descriptions appear in Roblox sessions too. They cost little and none of the
names clash (checked: no `roblox-*` and no `graphify`).

**Overlap with the old project:** `D:\Adobe Pr Exports\Ai Edits\.claude\skills` holds project copies with the
same names. Claude Code would then see both the user-level link and the project copy. The installer must not
touch that folder, because the project's CLAUDE.md protects originals. The doctor reports it as info: "old
project copies; work in channel folders under SHORTS_HOME".

### 2.7 Global CLAUDE.md block

The block goes between `<!-- >>> shorts-kit: managed by setup/kit.py; edit claude/CLAUDE.global.md in the kit >>> -->`
and `<!-- <<< shorts-kit <<< -->`. It sits next to the Roblox block, and the rest of the file is left alone.
Draft:

```
# Shorts Kit
- For ANY short-form video work (plan, script, voice, build, render, review, post), load the `shorts-kit`
  skill first; it routes to the playbooks and the channel's own CHANNEL.md.
- The kit is a git repo at `$SHORTS_KIT`; `~/.claude/skills/*` are links into it, so editing a skill IS a kit
  edit. Check with `python3 "$SHORTS_KIT/setup/kit.py" status` (Windows: `python`); commit with a why;
  push only when the owner says.
- Channels live in `$SHORTS_HOME/<Channel>/`; make a new one with `kit.py new-channel "<Name>"`.
- Generic lessons go into the kit the same day (shorts-kit INBOX.md), never only into one channel.
- Voice, posting and generation go through the ElevenLabs, Buffer and Higgsfield connectors. Never post,
  schedule or spend credits without the owner's OK for that exact video.
- Secrets: env vars (Windows) / login Keychain (macOS). Check presence only; never print or pass a key.
```

### 2.8 Plugins and MCP servers, non-interactively

**Plugins** (`manifest.plugins`, same code as the Roblox kit's `step_plugins`):

```
claude plugin marketplace list            # probe
claude plugin marketplace add DietrichGebert/ponytail
claude plugin install ponytail@ponytail --scope user
```

**Account plugins:** superpowers and frontend-design come with the Claude account in the desktop app.
- The manifest marks them `"source": "account"`. The doctor shows them as "check in the app: Customize >
  Plugins", because kit.py cannot see them.
- For CLI-only machines there is an opt-in, `--with-optional`:
  - `claude plugin marketplace add obra/superpowers-marketplace`, then
    `claude plugin install superpowers@superpowers-marketplace`
  - `claude plugin install frontend-design@claude-plugins-official`
  - Confirm both ids when building.
- Do not install them by default: in the app the account copies are already present, and a second copy would
  show its skills twice.

**MCP servers** (`manifest.mcp`, same compare-then-add logic as the Roblox kit's `step_mcp`):

| Name | Windows | macOS | Default |
|---|---|---|---|
| premiere-pro | `claude mcp add -s user premiere-pro -- npx -y premiere-pro-mcp@<pin>` (current proven form uses bare `npx`; if the app fails to spawn it, use `cmd /c npx`) | `-- {npx} -y premiere-pro-mcp@<pin>` with `{npx}` = absolute path (GUI apps on macOS do not get the shell PATH) | yes, if Premiere is installed |
| ffmpeg-skill | `-- {skills_python} <kit>/claude/skills/ffmpeg-skill/mcp/server.py` | same | optional |
| blender | not registered by this kit; the doctor says "provided by roblox-gamekit" when present | | no |

**Premiere at user scope or project scope?** Today it is project scope (`.mcp.json`). User scope is better:
every channel folder gets it, and channels need no `.mcp.json`. The pin moves to `manifest.json`. On a bump,
rerun `--install-cep` so the bridge matches the server (this fixes the 1.25.0 vs 1.31.0 skew).

**claude.ai connectors cannot be installed by a script.** They are tied to the account, so a laptop signed in
to the same account usually has them already. The manual-steps printout and the doctor say:
1. In the Claude app: Settings > Connectors. Make sure ElevenLabs, Buffer and Higgsfield are connected
   (optionally Canva and Google Drive), then enable them for the session from the + menu.
2. The agent then calls `session_connectors_status` (or the owner runs `/mcp`) to confirm each one reports
   "connected". A "needs_auth" row is fixed only by the owner signing in.

### 2.9 Doctor checks

| Area | Check | FAIL/WARN fix |
|---|---|---|
| kit | VERSION, dirty tree, ahead/behind | commit / sync |
| tools | python ≥3.11, node ≥22 (and within Remotion engines), npm, git, gh + `gh auth status`, uv, ffmpeg + ffprobe on PATH | `install --only tools` |
| claude | `claude --version` | `install --only claude` |
| venvs | each venv exists; imports pass (`faster_whisper`, `librosa`, `kokoro_onnx`); whisper: `ctranslate2.get_cuda_device_count()>0` on Windows/NVIDIA, else "CPU mode" info | `install --only venvs` |
| models | Kokoro files present + sha256; whisper model cached (info only) | `install --only models` |
| remotion | template `node_modules` present, remotion version = pin, `npx remotion browser ensure` done | `install --only remotion` |
| fonts | each manifest font installed for the user | `kit.py fonts` |
| premiere | Premiere found? bridge folder present, bridge version = server pin, PlayerDebugMode set | `install --only premiere`; open Window > Extensions > MCP Bridge |
| links | every kit skill linked; info on old project copies | `kit.py link [--replace]` |
| local-md, claude-md, settings | present / block present | rerun step |
| plugins | `ponytail@ponytail` in `claude plugin list`; account plugins: "check in app" | `install --only plugins` |
| mcp | `premiere-pro` registered with the pinned command | `install --only mcp` |
| env | SHORTS_KIT/HOME/AI_HOME set and exist | `install --only env`, restart the app |
| secrets | each manifest secret: set / not set (optional ones as info) | set-secret script |
| hardware | free disk ≥ 20 GB in SHORTS_AI_HOME; RAM (warn < 16 GB: use RAM guard); GPU name | info |
| connectors | cannot check from Python: printed as a manual check | the agent runs `session_connectors_status` |

### 2.10 Secrets

This is the same design as the Roblox kit:
- `setup/secrets/set-secret.ps1 -Name X` stores a hidden-input Windows user env var.
- `setup/secrets/set-secret.sh X` stores the value in the login Keychain under service `shorts-kit.X`, and the
  `~/.zprofile` block exports it.
- `kit.py secrets check` validates online and never shows a value.

**Today none is required.** Voice, posting and generation all go through connectors. The manifest lists these
as **optional**:

| Name | Why | Online check |
|---|---|---|
| `ELEVENLABS_API_KEY` | direct REST/`@remotion/elevenlabs` use, if ever needed | `GET https://api.elevenlabs.io/v1/user` with `xi-api-key` |
| `HF_TOKEN` | gated HF models only (not needed for faster-whisper turbo) | whoami-v2 (same as Roblox kit) |
| `PEXELS_API_KEY` / `PIXABAY_API_KEY` / `FREESOUND_API_KEY` | if other research picks stock/SFX APIs | per API |

`HF_TOKEN` is shared with the Roblox kit, so both kits read the same env var. On a Mac the Keychain prefixes
differ (`roblox-gamekit.` vs `shorts-kit.`), so a name must be set once per kit, or one kit reads the other's
item. Decide this at build time; reading both prefixes is the simplest option.

**Not secrets, and kept per channel:**
- Buffer org and channel ids
- ElevenLabs voice id (e.g. Declan Sage for Decoded)
- the hosting repo name

### 2.11 Own tools: one Python file instead of PowerShell + sh

The cleanest way to make the tools run on a Mac is to port the `.ps1` orchestration to Python in `tools/`,
once, instead of keeping PowerShell and sh twins. The Roblox kit keeps only bootstrap and secrets scripts as
`.ps1`/`.sh`.

| Python tool | Replaces | Notes |
|---|---|---|
| `safe_run.py` | safe-run.ps1 | free RAM via ctypes `GlobalMemoryStatusEx` (Windows) or `vm_stat`/`sysctl` (Mac). Low priority with `BELOW_NORMAL_PRIORITY_CLASS` (Windows) or `os.nice` (Mac). Poll every 1 s and kill the job below the threshold |
| `render_chunks.py`, `stills.py`, `zone_build.py` | the matching `.ps1` files | call `npx remotion render` through `safe_run` |
| `host_media.py` | decoded_host.ps1 | uses `gh`, git and `urllib` HEAD check for HTTP 200. Repo name read from the channel's `posting.json` |
| `transcribe.py` | | `--device auto`: cuda if `ctranslate2.get_cuda_device_count()`, else cpu with `int8`. Optional `--engine mlx` on a Mac. Same JSON output either way |
| others (voice_qa, voice_edit, words_ts, tts_kokoro, sfx_stem, review_kit, tile) | | already Python. Make paths relative or read from LOCAL.md / env |

Each tool states its venv in its header. LOCAL.md gives the agent the exact python path per venv.

### 2.12 New channel from the template

`kit.py new-channel "Swertz Decoded" --slug decoded` creates `$SHORTS_HOME/Swertz Decoded/`:

```
CLAUDE.md            from CLAUDE.md.tmpl: "load shorts-kit; this channel = <Name>; read CHANNEL.md"
CHANNEL.md           niche, audience, format (length, pacing), voice rules, hook rules, do/don't (filled by the agent with the owner)
brand.json           {"palette": {...hex...}, "fonts": {"caption": "Inter", "captionWeight": 800, ...}, "logo": "assets/logos/..."}
voice.json           {"provider": "elevenlabs"|"kokoro", "voice_id": "", "model": "eleven_v4", "settings": {"stability": 0.45, "similarity": 0.8}, "takes_per_call": 1}
posting.json         {"tz": "Asia/Kolkata", "slots": ["06:30","19:30"], "buffer": {"org": "", "youtube": "", "instagram": ""}, "youtube": {"categoryId": "28"}, "hosting_repo": ""}
queue.json           [] with the _readme rule "only items the owner approved"
remotion/            copy of template/remotion (npm ci on first build; cache is warm). NOTE: node_modules is 990 MB today,
                     so each channel costs ~1 GB of disk; fine for 2-3 channels. If channels multiply, switch to one shared
                     $SHORTS_HOME/_studio/remotion with src/channels/<slug>/ (decide when building).
assets/              fonts/ logos/ sfx/ (starts with the kit's own sfx pack)
videos/              one folder per short
research/
.gitignore           node_modules, out/, renders, voice takes
```

- **Placeholders:** `{{NAME}}`, `{{SLUG}}` and `{{SHORTS_KIT}}` are filled from the command.
- **Values from the owner:** the agent fills palette, voice id and posting ids by talking with the owner and
  calling the connectors read-only (`list_channels` on Buffer, list voices on ElevenLabs). Secrets never go in
  these files.
- **git:** `git init` the channel folder, local only, with no remote until the owner says.
- **Rerun safety:** a rerun on an existing channel adds only missing files.
- **Scheduled task:** the daily top-up is created from `claude/scheduled-tasks/daily-topup.md` via the
  scheduled-tasks tool, only after the owner says yes. The firstComment line comes out of the template.

### 2.13 macOS gotchas (checked against the Roblox kit's MAC.md experience)

- **Apple Silicon:** Homebrew is in `/opt/homebrew`. kit.py writes PATH into a `~/.zprofile` managed block,
  never `~/.zshenv`. Quit the app with Cmd+Q and reopen it to pick up the environment.
- **GUI PATH:** the Claude app does not get the shell PATH, so MCP commands use absolute paths (`{npx}`,
  `{uvx}` placeholders resolved by kit.py).
- **No CUDA:** use faster-whisper on CPU `int8` (large-v3-turbo is fine for 60 s shorts, about real time on an
  M-series). mlx-whisper is optional. No torch is needed on the Mac. Do not install whisperx or pyannote at all.
- **Kokoro on a Mac:**
  - onnxruntime and espeakng-loader have arm64 wheels. Verify espeakng-loader on the first Mac run.
  - The CoreML execution provider is optional. CPU is enough.
- **Remotion:**
  - The compositor and chrome-headless-shell have darwin-arm64 builds.
  - `setChromiumOpenGlRenderer('angle')` works on a Mac. Keep it, but verify WebGL/Three.js scenes on the
    first Mac render.
  - The system ffmpeg is only for our tools and skills. Remotion bundles its own.
- **Premiere on a Mac:** the CEP bridge path and `defaults write com.adobe.CSXS.<n> PlayerDebugMode 1` are
  needed. Check that `--install-cep` handles the Mac; the doctor verifies it.
- **PowerShell:** only `install.ps1` and `set-secret.ps1` stay Windows-only. Everything else is Python (2.11).
- **Folders:** keep `SHORTS_HOME` out of iCloud-synced Documents and Desktop. Quote every path: the Windows
  root has spaces (`D:\Ai Content Creation`). kit.py passes lists to subprocess, never shell strings.
- **Fonts:** copy to `~/Library/Fonts`. No admin needed.
- **Keychain:** `security add-generic-password -U -s shorts-kit.NAME -w` prompts for the value hidden.

### 2.14 Windows gotchas

- **Python Store stub:** a fresh Windows has a fake `python`. install.ps1 tests the version, not the name
  (copy the Roblox kit's `Find-Python`).
- **New terminal:** winget puts tools in `WinGet\Links`, so a new terminal is needed. kit.py `add_path()`s
  them for the rest of the run.
- **No admin needed:** junctions need neither admin nor Developer Mode.
- **Path length:** set `git config --global core.longpaths true`, because `node_modules` paths get deep.
- **Low RAM:** 16 GB machines must run renders and transcription through `safe_run.py`, as today.
- **Driver:** the NVIDIA driver must support CUDA 12.8 for the cu128 torch route. The doctor prints the GPU and
  driver. With no NVIDIA GPU, it falls back to CPU automatically.
- **Hosted CI runners:** they have no winget. Copy the Roblox workflow's choco/uv prerequisites step.

### 2.15 Manual steps the installer prints at the end (BY HAND)

1. Sign in to the Claude app and to Claude Code (`claude` once in a terminal).
2. Settings > Connectors: ElevenLabs, Buffer, Higgsfield connected (optional: Canva, Google Drive). Then the
   agent confirms them with `session_connectors_status`.
3. Check the account plugins in the app: superpowers, frontend-design (and humanizer, episode-to-content-pack
   if wanted).
4. `gh auth login` + `gh auth setup-git`, and the git name and email. The hosting repo must be reachable.
5. Adobe Creative Cloud: install Premiere Pro and sign in, then rerun `install --only premiere`. In Premiere,
   open Window > Extensions > MCP Bridge once.
6. Buffer web: YouTube and Instagram (business) channels connected to the Buffer org.
7. ElevenLabs: a paid plan before any take that will be posted (a licence rule; free-plan audio is not for
   commercial use).
8. Optional keys: `set-secret` for any optional secret.
9. Restart the Claude app (Windows) or quit and reopen it with Cmd+Q (Mac), then run `kit.py doctor`.
10. Per channel: `kit.py new-channel "<Name>"`, then fill CHANNEL.md, brand.json, voice.json and posting.json
    with the agent. Approve the daily top-up task if posting should run unattended (the computer must be on
    with the app open).

### 2.16 Things to decide or verify while building

1. Whisper on Windows: keep the proven torch cu128 venv (about 4 GB without whisperx/pyannote), or try
   `nvidia-cublas-cu12` + `nvidia-cudnn-cu12` wheels for a 1 GB venv? Prove the slim one in CI or on this PC
   before switching.
2. Confirm the Kokoro release URL, and the CLI ids `superpowers@superpowers-marketplace` and
   `frontend-design@claude-plugins-official`.
3. Remotion licence: free for individuals and small companies. Record the owner's status in NOTICE.md.
4. iart-ai and the Remotion motion-graphics pack folders ship no licence file. Check each upstream repo's licence before vendoring
   them into a (private) repo, and list them in NOTICE.md.
5. Font list: vendor the OFL TTFs (Inter, Geist, GeistMono, Unbounded, JetBrains Mono, Space Grotesk,
   Instrument Serif, Montserrat), so that both Premiere and offline renders work. The Remotion template should
   load them locally (`@remotion/fonts` + `staticFile`) instead of from Google at render time.
6. One premiere-pro pin for server and bridge. Doctor FAILs on a mismatch.
