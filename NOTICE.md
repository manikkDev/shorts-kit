# Notices and licences

Keep this repository **private**: several vendored skills ship without a licence file (marked "check upstream"
below), so they are kept for own use only until their upstream licence is confirmed.

## Vendored skills (`claude/skills/`, sources pinned in `setup/skills.lock.json`)

| Component | Upstream | Licence |
|---|---|---|
| remotion-best-practices, remotion-captions, remotion-create, remotion-docs, remotion-elements, remotion-interactivity, remotion-license, remotion-markup, remotion-multimedia, remotion-render, remotion-studio, remotion-upgrade | `remotion-dev/skills` @a3f4098a2a | Remotion skills repo terms (see the remotion-license skill) |
| animation-principles, motion-art-direction, shot-composition, color-motion, beat-sync-editing | `iart-ai/motion-design-skills` @b85e50c4ce | none in folder: check upstream |
| kinetic-typography | `iart-ai/kinetic-typography-skills` @2b79c81230 | none in folder: check upstream |
| cinematic-camera | `Liamrjohnston/remotion-motion-graphics-skill` @b860c7921f | none in folder: check upstream |
| threejs-fundamentals, threejs-react-three-fiber, threejs-lighting, threejs-materials, threejs-performance | `CloudAI-X/threejs-skills` | MIT (LICENSE in each folder) |
| ffmpeg-skill 4.40.8 (without its `docs/` demo media) | `kajisho5/ffmpeg-skill` | MIT |
| sound-effects (incl. the bundled `sfx/` pack) | `Barty-Bart/motion-graphics` | MIT code; bundled sounds per `sound-effects/LICENSES.md` (CC0); Mixkit sounds fetched at run time are not redistributable |
| storytelling-hooks | `yaxeen/storytelling-skills` | MIT |

## Fonts (`assets/fonts/`)

| Component | Upstream | Licence |
|---|---|---|
| Geist, Geist Mono (variable TTF) | Vercel Geist | SIL OFL 1.1 (`OFL-Geist*.txt`) |
| Unbounded (variable TTF) | Unbounded project | SIL OFL 1.1 (`OFL-Unbounded.txt`) |

## Downloaded by setup (not in git)

| Component | Upstream | Licence / terms |
|---|---|---|
| Remotion 4.0.547 and `@remotion/*` (npm, `template/remotion`) | remotion.dev | Remotion licence (remotion.dev/docs/license): free for individuals and small companies, a company licence above that size; check the current threshold there. Owner status: not recorded yet (ask the owner, then write it here). |
| premiere-pro-mcp 1.31.0 (server and CEP bridge, npm) | `leancoderkavy/premiere-pro-mcp` | MIT |
| faster-whisper, CTranslate2 (pip) | SYSTRAN, OpenNMT | MIT |
| faster-whisper large-v3-turbo model | `mobiuslabsgmbh/faster-whisper-large-v3-turbo` (Hugging Face) | MIT (Whisper weights) |
| torch cu128 wheels (Windows NVIDIA only) | pytorch.org | BSD-3-Clause; bundled NVIDIA CUDA libraries under NVIDIA's EULA |
| kokoro-onnx, Kokoro v1.0 model files (optional) | `thewh1teagle/kokoro-onnx` | MIT code; Kokoro-82M weights Apache-2.0 |
| librosa, soundfile, scipy, numpy, Pillow (pip) | their projects | ISC / BSD-3-Clause / MIT-CMU (Pillow) |

## Services used through connectors or keys (terms apply per account)

| Service | Terms that matter |
|---|---|
| ElevenLabs | free-plan audio is not for commercial use: a paid plan before any posted take |
| Buffer, Higgsfield, Canva | their account terms |
| Pexels, Pixabay, Freesound, Smithsonian Open Access | per-asset licence; log every used asset in the short's `assets-licence.md` |
