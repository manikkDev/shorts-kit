"""Free POST-FIX edits on a voice take: trim the start, add or remove silence. Writes the edited WAV and the word
times moved to match (so captions and video follow the edited voice).
venv: audio (numpy; needs ffmpeg on PATH)

  python -I "$SHORTS_KIT/tools/voice_edit.py" <take.mp3> <words.json> <edits.json> <out.wav> <out-words.json>

edits.json: {"trim_start": 0.05, "insert": [[52.58, 0.32]], "remove": [[41.9, 42.23]],
             "replace": [[30.12, 33.40, "take1-L07.mp3", "take1-L07.el-words.json"]]}
- All times are in the ORIGINAL take. Insert and remove points must sit inside a silence (voice_qa lists them).
- replace: splice a re-taken line (tools/el_tts.py --lines) over [t0, t1]; both ends inside a silence. The new line is
  gain-matched to the voiced level of the old line it replaces. 5th value "neighbours": match the take 4 s either
  side instead (when the old line itself was too loud or quiet); a number: that gain in dB. Its words replace the
  old words inside [t0, t1]. Paths are relative to edits.json.
- words.json: {"words": [[text, start, end], ...]} (ElevenLabs alignment, see take1.el-words.json).
"""
import json
import os
import subprocess
import sys

import numpy as np

SR = 44100
FADE = int(0.005 * SR)  # 5 ms fades at every join: no clicks even if a cut lands on low noise


def load(path):
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", path, "-vn", "-ac", "1", "-ar", str(SR),
                          "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()


def fade_edges(x):
    if len(x) > 2 * FADE:
        x[:FADE] *= np.linspace(0, 1, FADE, dtype=np.float32)
        x[-FADE:] *= np.linspace(1, 0, FADE, dtype=np.float32)
    return x


def voiced_db(x):
    """Mean level of the voiced 10 ms frames (louder than the loud level - 35 dB, as voice_qa does)."""
    n = int(0.01 * SR)
    d = 10 * np.log10((x[: len(x) // n * n].reshape(-1, n) ** 2).mean(1) + 1e-12)
    v = d[d > np.percentile(d, 95) - 35]
    return 10 * np.log10(np.mean(10 ** (v / 10)))


def build(a, edits, reps=()):
    """-> (edited audio, list of (orig_time, shift) breakpoints, [(t0, t1, out_t0, words)] for replaced lines)."""
    ops = [(t, "ins", d) for t, d in edits.get("insert", [])] + [(t0, "rem", t1) for t0, t1 in edits.get("remove", [])]
    ops += [(r[0], "rep", r) for r in reps]
    ops.sort(key=lambda o: o[0])
    t0 = edits.get("trim_start", 0.0)
    pieces, cur, shift, marks, done = [], t0, -t0, [(0.0, -t0)], []
    for t, kind, v in ops:
        assert t > cur, f"edit at {t} overlaps an earlier edit"
        pieces.append(fade_edges(a[int(cur * SR):int(t * SR)].copy()))
        if kind == "ins":
            pieces.append(np.zeros(int(v * SR), np.float32))
            shift += v
            cur = t
        elif kind == "rem":
            shift -= v - t
            cur = v
        else:
            _, t1, y, words = v
            done.append((t, t1, round(t + shift, 3), words))
            pieces.append(fade_edges(y.copy()))
            shift += len(y) / SR - (t1 - t)
            cur = t1
        marks.append((t if kind == "ins" else v if kind == "rem" else v[1], shift))
    pieces.append(fade_edges(a[int(cur * SR):].copy()))
    return np.concatenate(pieces), marks, done


def moved(t, marks):
    s = marks[0][1]
    for at, sh in marks:
        if t >= at:
            s = sh
    return round(t + s, 3)


def main():
    if len(sys.argv) != 6:
        sys.exit(__doc__)
    take, words_in, edits_in, out_wav, words_out = sys.argv[1:]
    a = load(take)
    with open(edits_in, encoding="utf-8") as f:
        edits = json.load(f)
    base = os.path.dirname(os.path.abspath(edits_in))
    reps = []
    for r in edits.get("replace", []):
        t0, t1, line_audio, line_words = r[:4]
        ln = load(os.path.join(base, line_audio))
        mode = r[4] if len(r) > 4 else "old line"
        ref = (np.concatenate([a[max(0, int((t0 - 4) * SR)):int(t0 * SR)], a[int(t1 * SR):int((t1 + 4) * SR)]])
               if mode == "neighbours" else a[int(t0 * SR):int(t1 * SR)])
        g = mode if isinstance(mode, (int, float)) else voiced_db(ref) - voiced_db(ln)
        print(f"replace {t0:.2f}-{t1:.2f}s with {line_audio} ({len(ln) / SR:.2f}s), gain {g:+.1f} dB")
        with open(os.path.join(base, line_words), encoding="utf-8") as f:
            reps.append((t0, t1, ln * np.float32(10 ** (g / 20)), json.load(f)["words"]))
    y, marks, done = build(a, edits, reps)
    # self-check: the length changes by exactly the edits
    want = len(a) / SR - edits.get("trim_start", 0) + sum(d for _, d in edits.get("insert", [])) \
        - sum(t1 - t0 for t0, t1 in edits.get("remove", [])) + sum(len(r[2]) / SR - (r[1] - r[0]) for r in reps)
    assert abs(len(y) / SR - want) < 0.01, (len(y) / SR, want)
    pcm = (np.clip(y, -1, 1) * 32767).astype("<i2").tobytes()
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-",
                    out_wav], input=pcm, check=True)
    with open(words_in, encoding="utf-8") as f:
        src = json.load(f)
    words = [[w, moved(s, marks), moved(e, marks)] for w, s, e in src["words"]
             if not any(t0 <= s and e <= t1 for t0, t1, _, _ in done)]
    for _, _, out_t0, new in done:  # the re-taken line's own alignment, placed where it now sits
        words += [[w, round(s + out_t0, 3), round(e + out_t0, 3)] for w, s, e in new]
    words.sort(key=lambda w: w[1])
    with open(words_out, "w", encoding="utf-8") as f:
        json.dump({"source": f"{words_in} after voice_edit.py {edits_in}", "words": words}, f, ensure_ascii=False)
    print(f"{len(a) / SR:.2f}s -> {len(y) / SR:.2f}s, shifts {marks}")


if __name__ == "__main__":
    main()
