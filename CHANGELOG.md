# Changelog

Newest first. One entry per change another machine or agent must know about.

## 0.1.0 - 2026-12-07

First release, distilled from the first Swertz Decoded shorts and the Windows video PC's inventory
(`research/07-*`).

- Setup: `setup/kit.py` (install, doctor, status, sync, link/unlink, local-md, secrets, new-channel, fonts)
  for Windows and macOS, modelled on the Roblox kit's; one-command installers; Keychain / user-env secrets
  scripts (`shorts-kit.` prefix, also reads `roblox-gamekit.`); one pinned manifest.
- Python venvs from pinned files: `whisper` (faster-whisper only; CUDA cu128 on NVIDIA Windows, CPU int8
  elsewhere; no whisperx/pyannote, about half the old 8 GB venv), `audio` (numpy, soundfile, librosa, scipy,
  Pillow), optional `tts` (Kokoro).
- Premiere Pro MCP moves to user scope with ONE pin (1.31.0) for server and CEP bridge; the doctor fails on a
  mismatch.
- Skills: the `shorts-kit` router and playbooks plus 27 vendored third-party skills (`setup/skills.lock.json`).
- Tools: the PowerShell orchestration ported to Python (`safe_run`, `render_chunks`, `stills`);
  `transcribe.py --device auto` (CUDA or CPU); `review_kit` and `tile` with portable fonts and paths.
- Templates: `template/channel` (CHANNEL.md, brand/voice/posting/queue json, per-short folder) and
  `template/remotion` (Remotion 4.0.547).
