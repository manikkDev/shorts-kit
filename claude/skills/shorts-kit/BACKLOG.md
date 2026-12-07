# Backlog: planned changes to the kit

- earshot is installed (measure only). Try `earshot measure` on the next short's SFX picks; decide after 3 shorts whether the `listen` extra (~1.1 GB) is worth asking for.
- Prove a slim whisper venv on Windows (cublas/cudnn wheels instead of torch cu128) before switching (research/07 §2.16).
- First Mac run: verify Kokoro arm64, WebGL/three.js renders, the Premiere bridge, fonts.
- Re-rank hook types and caption systems from the experiment log after 20 posts.
- Add the script ban-list check (AI tells, filler) to `voice_qa.py pre`; today it is a manual grep.
- Tune `mix_qa.py` thresholds on the next 3 shorts.
