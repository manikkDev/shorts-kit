# Setting up a Mac (Apple Silicon)

From a Mac with only the Claude app to the same working setup as the Windows PC. About 30–45 minutes, most of it
downloads. Written 2026-12-07 from the Windows inventory and the Roblox kit's Mac experience; it has not run on
a real Mac yet: the first time through, fix anything that differs here and commit it.

**BY HAND** marks what only you can do (a password, a click, a sign-in, a key). "New window" means a new
Terminal window (Cmd+N): the shell setup is read when a window opens. Never paste a key into Claude, a file or
a command line: keys go in through the hidden prompt in Part C.

## Where things go

| What | Where |
|---|---|
| Channels (`SHORTS_HOME`) | `~/ShortsStudio` (not Documents or Desktop: iCloud may sync those) |
| The kit (`SHORTS_KIT`) | `~/ShortsStudio/shorts-kit` |
| Venvs, models, caches (`SHORTS_AI_HOME`) | `~/ShortsStudio/_shorts-ai` |
| Fonts | `~/Library/Fonts` |
| Premiere CEP bridge | `~/Library/Application Support/Adobe/CEP/extensions/MCPBridgeCEP` |
| Keys | the login Keychain, items `shorts-kit.<NAME>` (`roblox-gamekit.<NAME>` is read too, e.g. HF_TOKEN) |
| Shell setup | one block at the end of `~/.zprofile`, written by the kit |

## Part A. Four things by hand (Terminal)

1. **Command Line Tools** (gives git). BY HAND: click Install in the dialog and wait.
   ```zsh
   xcode-select --install
   ```
2. **Homebrew.** BY HAND: your Mac password.
   ```zsh
   /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
   echo 'eval "$(/opt/homebrew/bin/brew shellenv)"' >> ~/.zprofile && eval "$(/opt/homebrew/bin/brew shellenv)"
   ```
3. **GitHub.** BY HAND: sign in in the browser, enter the one-time code.
   ```zsh
   brew install gh
   gh auth login --hostname github.com --git-protocol https --web
   gh auth setup-git
   git config --global user.name  "<same as on the PC>"
   git config --global user.email "<same as on the PC>"
   ```
4. **The kit.**
   ```zsh
   mkdir -p ~/ShortsStudio && gh repo clone <owner>/shorts-kit ~/ShortsStudio/shorts-kit
   ```
   Check: `cat ~/ShortsStudio/shorts-kit/VERSION` prints a version.

## Part B. The installer

```zsh
bash ~/ShortsStudio/shorts-kit/setup/install.sh --dry-run --yes   # the plan, changes nothing
bash ~/ShortsStudio/shorts-kit/setup/install.sh                   # asks before each install (--yes skips)
```

In order, it:
1. installs `git gh python@3.13 node@22 uv ffmpeg` with Homebrew;
2. installs the Claude Code CLI (`~/.local/bin/claude`; the app does not put one on PATH);
3. makes the venvs with uv in `_shorts-ai/venvs`: **whisper** from `whisper-cpu.txt` (faster-whisper on the CPU,
   int8; no torch, no CUDA on a Mac) and **audio**; **tts** (Kokoro) only with `--with-optional`;
4. with `--with-optional`: downloads the Kokoro model files (SHA-256 checked) and pre-pulls whisper
   large-v3-turbo (1.6 GB; otherwise it downloads on the first transcription);
5. runs `npm ci` in `template/remotion` (Remotion 4.0.547, about 1 GB; warms the npm cache) and
   `npx remotion browser ensure` (the arm64 headless Chrome);
6. copies the kit's fonts to `~/Library/Fonts`;
7. if Premiere Pro is installed: the CEP bridge (`npx -y premiere-pro-mcp@<pin> --install-cep`),
   `defaults write com.adobe.CSXS.<n> PlayerDebugMode 1`, then its `--doctor`;
8. links the kit's skills into `~/.claude/skills/` (symlinks) and the agents into each channel;
9. writes `LOCAL.md` (this Mac's venv pythons), the kit block in `~/.claude/CLAUDE.md`, missing Claude
   settings, the ponytail plugin, the `premiere-pro` MCP server (absolute `npx` path: the app lacks the shell
   PATH);
10. writes the `~/.zprofile` block (PATH, `SHORTS_*`, keys read from the Keychain);
11. runs the doctor and prints what is left for you.

## Part C. By hand, after the installer

1. **Keys** (hidden prompt, typed twice, validated online, never shown):
   ```zsh
   cd ~/ShortsStudio/shorts-kit
   setup/secrets/set-secret.sh ELEVENLABS_API_KEY      # recommended (tools/el_tts.py)
   ```
   Optional: `PEXELS_API_KEY`, `PIXABAY_API_KEY`, `FREESOUND_API_KEY`, `SMITHSONIAN_API_KEY`, `HF_TOKEN`.
   Remove one: `set-secret.sh --remove NAME`.
2. **Claude CLI sign-in**: new window, run `claude`, sign in with the same account, `/exit`.
3. **Connectors**: Claude app > Settings > Connectors: ElevenLabs, Buffer, Higgsfield connected (optional:
   Canva, Google Drive). In a session, the agent runs `session_connectors_status`: each must say "connected".
4. **Account plugins**: check superpowers and frontend-design in the app (Customize > Plugins).
5. **Premiere Pro** (optional): install with Creative Cloud and sign in, then
   `python3 setup/kit.py install --only premiere,mcp`; in Premiere: Window > Extensions > MCP Bridge once.
6. **Restart Claude**: quit the app completely with **Cmd+Q** and reopen it (it reads the shell setup only when
   it starts).

## Part D. Checks

1. `python3 ~/ShortsStudio/shorts-kit/setup/kit.py doctor` shows no FAIL.
2. Whisper on the CPU: `~/ShortsStudio/_shorts-ai/venvs/whisper/bin/python -I ~/ShortsStudio/shorts-kit/tools/transcribe.py <a short wav> /tmp/t.json`
   prints `device=cpu/int8` (about real time for a 60 s short on an M-series).
3. RAM guard: `python3 -I ~/ShortsStudio/shorts-kit/tools/safe_run.py -- python3 -c "print(1)"` prints `DONE`.
4. A channel: `python3 setup/kit.py new-channel "Test Channel" --slug test`, `npm ci` in its `remotion/`, render
   two stills with `tools/stills.py` (check WebGL / three.js scenes look the same as on the PC).

## Windows habits, Mac versions

| On Windows | On the Mac |
|---|---|
| `python` | `python3` |
| `setup\secrets\set-secret.ps1 -Name X` | `setup/secrets/set-secret.sh X` |
| venv python `...\venvs\<name>\Scripts\python.exe` | `.../venvs/<name>/bin/python` |
| Free memory: Task Manager | `memory_pressure`, or `tools/safe_run.py` (reads `vm_stat`) |
| Fonts in `%LOCALAPPDATA%\Microsoft\Windows\Fonts` | `~/Library/Fonts` |
| CUDA whisper (`int8_float16`) | CPU whisper (`int8`); `mlx-whisper` is a possible later speed-up |

## Troubleshooting

| Symptom | Fix |
|---|---|
| `brew: command not found` | `eval "$(/opt/homebrew/bin/brew shellenv)"`; new window |
| `SHORTS_KIT` empty in a new window | `grep -c '>>> shorts-kit' ~/.zprofile` must print 1 (rerun `kit.py install --only env`) |
| `externally-managed-environment` from pip | never pip into Homebrew's Python; tools run with the venv pythons in `LOCAL.md` |
| A venv broke after `brew upgrade` | `rm -rf ~/ShortsStudio/_shorts-ai/venvs/<name>`, then `kit.py install --only venvs` |
| espeak / phonemizer error in the tts venv | check `espeakng-loader` installed an arm64 wheel; report it in the kit's INBOX |
| Claude app does not see a key, PATH or MCP | Cmd+Q and reopen; then a new session |
| `premiere-pro` MCP fails to start | `kit.py doctor`: bridge version must equal the pin; rerun `install --only premiere,mcp` |
| A key is stored but nothing sees it | `kit.py secrets status`; unlock the login Keychain; Cmd+Q the app |

## Not yet checked on a real Mac

- `premiere-pro-mcp --install-cep` writes the bridge to the Mac path above;
- espeakng-loader / onnxruntime arm64 wheels for the pinned versions;
- Remotion WebGL (`setChromiumOpenGlRenderer('angle')`) scenes render the same as on the PC;
- that symlinked skills show up in a Claude session (`claude -p ... --output-format stream-json`, init event).
