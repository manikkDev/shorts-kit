"""ElevenLabs text to speech for one short: ONE full take, or re-takes of listed lines, through the direct API
`/with-timestamps` endpoint, so every take has a request id (for stitching) and exact word times.
venv: none (stdlib)

  python -I el_tts.py <script.voice.txt> <out_prefix> [--dry-run] [--voice-json P] [--seed N]
  python -I el_tts.py <script.voice.txt> <out_prefix> --lines 5,9 --take voice/take1 [--context-text] [--dry-run]

Full take (no --lines): the whole script (lines joined with a newline) in one request. Writes
  <out_prefix>.mp3  .request-id.txt  .el-words.json ({"words": [[w, s, e], ...], "alignment": raw})  .settings.json
Line re-takes (--lines, 1-based script lines): one request per line, same model, voice, settings and seed as the
take. Writes <out_prefix>-L05.mp3 (+ the same 3 side files) per line.
  --take PREFIX     the full take: its request id goes in previous_request_ids (stitching). Must be < 2 h old.
  --context-text    when the take is older than 2 h: send the neighbour lines as previous_text / next_text instead.
  --prev ID / --next ID   extra request ids (max 3 each).
--dry-run prints the request body, characters and the credit estimate, and checks the key is present. It never calls
the API and never reads the key's value out loud.

voice.json (channel root; found by walking up from the script, or --voice-json):
  {"provider": "elevenlabs", "voice_id": "...", "model": "eleven_v4",
   "settings": {"stability": 0.45, "similarity": 0.80}, "output_format": "mp3_44100_192",
   "language_code": "en", "pronunciation_dictionaries": [{"pronunciation_dictionary_id": "...", "version_id": "..."}]}
Seed: --seed, else the take's seed, else voice.json "seed", else the short folder's date (YYYY-MM-DD -> YYYYMMDD).
Key: env ELEVENLABS_API_KEY, or on macOS the Keychain item "shorts-kit.ELEVENLABS_API_KEY". Never printed.
"""
import argparse
import base64
import json
import os
import pathlib
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request

API = "https://api.elevenlabs.io/v1/text-to-speech/{voice}/with-timestamps?output_format={fmt}"
CREDITS_PER_CHAR = {"eleven_v4": 1.0, "eleven_v3": 1.0, "eleven_multilingual_v2": 1.0,
                    "eleven_v4_turbo": 0.5, "eleven_flash_v2_5": 0.5}
NO_TAGS = {"eleven_multilingual_v2", "eleven_flash_v2_5", "eleven_turbo_v2_5"}  # they read [tags] out loud
CAP = 1800  # credits per short without the owner's OK (references/house-numbers.md)
STITCH_MAX_AGE = 2 * 3600


def api_key():
    k = os.environ.get("ELEVENLABS_API_KEY", "").strip()
    if not k and sys.platform == "darwin":
        r = subprocess.run(["security", "find-generic-password", "-s", "shorts-kit.ELEVENLABS_API_KEY", "-w"],
                           capture_output=True, text=True)
        k = r.stdout.strip() if r.returncode == 0 else ""
    return k


def find_voice_json(script):
    for d in pathlib.Path(script).resolve().parents:
        if (d / "voice.json").is_file():
            return d / "voice.json"
    sys.exit("voice.json not found above the script; pass --voice-json")


def default_seed(script):
    m = re.search(r"(\d{4})-(\d{2})-(\d{2})", str(pathlib.Path(script).resolve()))
    return int("".join(m.groups())) if m else None


def words_from_alignment(al):
    """ElevenLabs character alignment -> [[word, start, end]]; text inside [..] (audio tags) is dropped."""
    out, cur, s, e, depth = [], "", None, None, 0
    for ch, t0, t1 in zip(al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]):
        if ch == "[":
            depth += 1
            continue
        if ch == "]":
            depth = max(0, depth - 1)
            continue
        if depth or ch.isspace():
            if cur:
                out.append([cur, round(s, 3), round(e, 3)])
                cur = ""
            continue
        if not cur:
            s = t0
        cur, e = cur + ch, t1
    if cur:
        out.append([cur, round(s, 3), round(e, 3)])
    return out


def call(url, body, key):
    req = urllib.request.Request(url, data=json.dumps(body).encode(), method="POST",
                                 headers={"xi-api-key": key, "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            meta = {h: r.headers.get(h) for h in ("request-id", "x-character-count", "history-item-id")}
            return json.load(r), meta
    except urllib.error.HTTPError as e:  # the body is ElevenLabs' error text; it never contains our key
        sys.exit(f"ElevenLabs HTTP {e.code}: {e.read().decode('utf-8', 'replace')[:600]}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("script")
    ap.add_argument("out_prefix")
    ap.add_argument("--voice-json")
    ap.add_argument("--seed", type=int)
    ap.add_argument("--lines", help="1-based script lines to re-take, e.g. 5,9")
    ap.add_argument("--take", help="prefix of the full take (for its request id, seed and age)")
    ap.add_argument("--context-text", action="store_true")
    ap.add_argument("--prev", action="append", default=[])
    ap.add_argument("--next", action="append", default=[])
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    lines = [l.strip() for l in pathlib.Path(a.script).read_text(encoding="utf-8").splitlines() if l.strip()]
    vj_path = pathlib.Path(a.voice_json) if a.voice_json else find_voice_json(a.script)
    vj = json.loads(vj_path.read_text(encoding="utf-8"))
    if vj.get("provider", "elevenlabs") != "elevenlabs":
        sys.exit(f"{vj_path}: provider is {vj.get('provider')!r}, not elevenlabs")
    model, voice = vj.get("model", "eleven_v4"), vj.get("voice_id")
    assert voice, f"{vj_path}: voice_id is empty"
    st = vj.get("settings", {})
    fmt = vj.get("output_format", "mp3_44100_192")

    take = {}
    if a.take:
        take = json.loads(pathlib.Path(a.take + ".settings.json").read_text(encoding="utf-8"))
        if take.get("model_id", model) != model:
            sys.exit(f"take was {take['model_id']}, voice.json says {model}: never mix models inside one short")
    seed = a.seed or take.get("seed") or vj.get("seed") or default_seed(a.script)
    assert seed, "no seed: pass --seed YYYYMMDD"

    base = {"model_id": model, "language_code": vj.get("language_code", "en"), "seed": int(seed),
            "voice_settings": {"stability": st.get("stability", 0.45),
                               "similarity_boost": st.get("similarity", st.get("similarity_boost", 0.80))},
            "apply_text_normalization": "auto"}
    if vj.get("pronunciation_dictionaries"):
        base["pronunciation_dictionary_locators"] = vj["pronunciation_dictionaries"][:3]

    # jobs: (suffix, text, extra body fields)
    if not a.lines:
        jobs = [("", "\n".join(lines), {})]
    else:
        prev, nxt = list(a.prev), list(a.next)
        age = time.time() - take.get("created_unix", 0) if take else None
        if take and not a.context_text:
            if age > STITCH_MAX_AGE:
                sys.exit(f"the take is {age / 3600:.1f} h old; request ids expire after 2 h. Use --context-text.")
            prev = [take["request_id"]] + prev
        jobs = []
        for n in [int(x) for x in a.lines.split(",")]:
            assert 1 <= n <= len(lines), f"line {n} is not in the script ({len(lines)} lines)"
            extra = {}
            if prev:
                extra["previous_request_ids"] = prev[-3:]
            if nxt:
                extra["next_request_ids"] = nxt[:3]
            if a.context_text:  # plain neighbour text; whether it is billed is UNVERIFIED (check usage before/after)
                plain = lambda t: re.sub(r"\[[^\]]*\]\s*", "", t).strip()
                if n > 1:
                    extra["previous_text"] = plain(lines[n - 2])
                if n < len(lines):
                    extra["next_text"] = plain(lines[n])
            jobs.append((f"-L{n:02d}", lines[n - 1], extra))

    tagged = any("[" in t for _, t, _ in jobs)
    if tagged and model in NO_TAGS:
        sys.exit(f"{model} reads [audio tags] out loud; use eleven_v4 (or eleven_v3) for a tagged script")
    chars = sum(len(t) for _, t, _ in jobs)
    credits = chars * CREDITS_PER_CHAR.get(model, 1.0)
    url = API.format(voice=voice, fmt=fmt)

    print(f"model {model}, voice {voice}, seed {seed}, format {fmt}, {len(jobs)} request(s)")
    print(f"characters {chars}, credits about {credits:.0f} ({CREDITS_PER_CHAR.get(model, 1.0)}/char)"
          + (f"  WARNING: over the {CAP}-credit cap per short; ask the owner first" if credits > CAP else ""))
    if a.dry_run:
        for suffix, text, extra in jobs:
            print(f"\nPOST {url}\n" + json.dumps({"text": text, **base, **extra}, indent=2, ensure_ascii=False))
        print(f"\nkey present: {bool(api_key())} (value not shown). Dry run: nothing was sent, no credits used.")
        return

    key = api_key()
    if not key:
        sys.exit("ELEVENLABS_API_KEY is not set (env, or Keychain item shorts-kit.ELEVENLABS_API_KEY on macOS)")
    for suffix, text, extra in jobs:
        out = a.out_prefix + suffix
        pathlib.Path(out).parent.mkdir(parents=True, exist_ok=True)
        if pathlib.Path(out + ".mp3").exists():
            sys.exit(f"{out}.mp3 exists; never overwrite a take, pick a new prefix")
        body = {"text": text, **base, **extra}
        js, meta = call(url, body, key)
        pathlib.Path(out + ".mp3").write_bytes(base64.b64decode(js["audio_base64"]))
        pathlib.Path(out + ".request-id.txt").write_text(meta.get("request-id") or "", encoding="utf-8")
        al = js.get("alignment") or {}
        words = words_from_alignment(al) if al else []
        pathlib.Path(out + ".el-words.json").write_text(json.dumps(
            {"source": f"ElevenLabs alignment of {out}.mp3", "words": words, "alignment": al,
             "normalized_alignment": js.get("normalized_alignment")}, ensure_ascii=False), encoding="utf-8")
        settings = {**{k: v for k, v in body.items() if k != "text"}, "voice_id": voice, "output_format": fmt,
                    "characters": len(text), "request_id": meta.get("request-id"),
                    "x_character_count": meta.get("x-character-count"), "created_unix": int(time.time()),
                    "created_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
        pathlib.Path(out + ".settings.json").write_text(json.dumps(settings, indent=2), encoding="utf-8")
        print(f"wrote {out}.mp3 ({len(words)} words, request id {meta.get('request-id')})")


def _selftest():
    al = {"characters": list("[curious] Hi you."),
          "character_start_times_seconds": [i * 0.1 for i in range(17)],
          "character_end_times_seconds": [i * 0.1 + 0.1 for i in range(17)]}
    assert words_from_alignment(al) == [["Hi", 1.0, 1.2], ["you.", 1.3, 1.7]], words_from_alignment(al)


if __name__ == "__main__":
    _selftest()
    main()
