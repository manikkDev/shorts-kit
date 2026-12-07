"""Build one sound-effects stem (WAV, 48 kHz stereo) from a cue list.
venv: audio (numpy, librosa, soundfile)

Usage:  <audio venv python> -I "$SHORTS_KIT/tools/sfx_stem.py" <cues.json> <out.wav>

cues.json: {"length": seconds, "peak_db": -6, "roots": {"k": "folder", ...},
            "cues": [{"t": 1.82, "f": "k:interface-sounds/Audio/glass_001.ogg", "db": -8,
                      "semi": 3, "pan": -0.2, "fade": 0.3, "lp": 4000, "len": 0.5}, ...],
            "tone": [{"t0": 0, "t1": 13.3, "db": -38, "duck": [[11.2, 11.69]]}]}
t = time the sound's ATTACK should land. semi = pitch in semitones (by resampling). pan -1..1.
Mixing is done with numpy (ffmpeg amix fails with many inputs).
A relative root or file path is read relative to the cues.json folder, so a short's folder can move.
"""
import json
import os
import sys

import librosa
import numpy as np
import soundfile as sf

SR = 48000


def load(path, semi=0.0):
    y, _ = librosa.load(path, sr=SR, mono=True)
    if semi:
        y = librosa.resample(y, orig_sr=SR, target_sr=int(SR / (2 ** (semi / 12.0))))
    return y.astype(np.float32)


def lowpass(y, hz):
    # one-pole low-pass, run twice
    a = np.exp(-2 * np.pi * hz / SR)
    out = np.empty_like(y)
    for _ in range(2):
        acc = 0.0
        for i in range(len(y)):
            acc = (1 - a) * y[i] + a * acc
            out[i] = acc
        y = out.copy()
    return y


def main():
    if len(sys.argv) != 3 or sys.argv[1] in ("-h", "--help"):
        sys.exit(__doc__)
    spec = json.load(open(sys.argv[1], encoding="utf-8"))
    base = os.path.dirname(os.path.abspath(sys.argv[1]))
    n = int(spec["length"] * SR)
    mix = np.zeros((n, 2), dtype=np.float32)
    roots = spec.get("roots", {})

    for c in spec["cues"]:
        f = c["f"]
        if ":" in f and f.split(":", 1)[0] in roots:
            k, rest = f.split(":", 1)
            f = roots[k] + "/" + rest
        f = os.path.join(base, f)  # unchanged when f is absolute
        y = load(f, c.get("semi", 0.0))
        if "len" in c:
            y = y[: int(c["len"] * SR)]
        if "lp" in c:
            y = lowpass(y, c["lp"])
        fade = int(c.get("fade", 0.03) * SR)
        if fade > 0 and len(y) > fade:
            y[-fade:] *= np.linspace(1, 0, fade, dtype=np.float32)
        fin = int(c.get("fadein", 0.0) * SR)
        if fin > 0 and len(y) > fin:
            y[:fin] *= np.linspace(0, 1, fin, dtype=np.float32)
        # place so the loudest early transient sits on t (lead = time to peak, capped)
        lead = 0
        if c.get("align", "start") == "peak":
            lead = int(np.argmax(np.abs(y)))
        s = int(c["t"] * SR) - lead
        g = 10 ** (c.get("db", 0) / 20.0)
        pan = c.get("pan", 0.0)
        gl, gr = g * np.sqrt((1 - pan) / 2) * 1.414, g * np.sqrt((1 + pan) / 2) * 1.414
        a, b = max(0, s), min(n, s + len(y))
        if b <= a:
            continue
        seg = y[a - s : b - s]
        mix[a:b, 0] += seg * gl
        mix[a:b, 1] += seg * gr

    # room tone: soft brown noise, deterministic
    for tn in spec.get("tone", []):
        rng = np.random.default_rng(7)
        a, b = int(tn["t0"] * SR), min(n, int(tn["t1"] * SR))
        w = rng.standard_normal(b - a).astype(np.float32)
        brown = np.cumsum(w)
        brown -= np.linspace(brown[0], brown[-1], len(brown))
        brown = brown - np.convolve(brown, np.ones(4800) / 4800, mode="same")  # remove drift (high-pass ~10 Hz)
        brown /= np.max(np.abs(brown)) + 1e-9
        env = np.ones(b - a, dtype=np.float32)
        edge = int(0.4 * SR)
        env[:edge] = np.linspace(0, 1, edge)
        env[-edge:] = np.linspace(1, 0, edge)
        for d0, d1 in tn.get("duck", []):
            i0, i1 = int(d0 * SR) - a, int(d1 * SR) - a
            r = int(0.12 * SR)
            env[max(0, i0 - r) : i0] *= np.linspace(1, 0, min(r, i0))[-(i0 - max(0, i0 - r)) :]
            env[i0:i1] = 0
            env[i1 : i1 + r] *= np.linspace(0, 1, r)[: max(0, min(r, len(env) - i1))]
        g = 10 ** (tn["db"] / 20.0)
        mix[a:b, 0] += brown * env * g
        mix[a:b, 1] += np.roll(brown, 977) * env * g

    peak = np.max(np.abs(mix)) + 1e-9
    target = 10 ** (spec.get("peak_db", -6) / 20.0)
    if peak > target:
        mix *= target / peak
    sf.write(sys.argv[2], mix, SR, subtype="PCM_24")
    print(f"OK {sys.argv[2]}  length={spec['length']}s  cues={len(spec['cues'])}  raw_peak={20*np.log10(peak):.1f} dBFS")


if __name__ == "__main__":
    main()
