"""Mix one short: voice + SFX cues on the real word times + ducked music -> 3 stems, mix, master, MP4, mix_qa.
venv: audio (numpy, librosa, soundfile; ffmpeg on PATH)

Lives in <Channel>/videos/<YYYY-MM-DD-slug>/sound/mix_short.py. Edit only the CONFIG, CUES and BEDS blocks.
  <audio venv python> -I sound/mix_short.py
Writes into sound/: voice.wav, sfx.wav, music.wav (post-gain, pre-master; for mix_qa), sounds.json (the cue list
with sync times and files), mix-<V>.wav, master-<V>.wav. With PREMASTER set it muxes export/<slug>-<V>.mp4 (never
overwrites). Then runs $SHORTS_KIT/tools/mix_qa.py on the stems and the MP4. Exit 1 if mix_qa fails.
Method and numbers: shorts-kit references/sound.md and house-numbers.md.
"""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

import librosa
import numpy as np
import soundfile as sf

sys.stdout.reconfigure(line_buffering=True)  # keep our lines in order with mix_qa's output
HERE = Path(__file__).resolve().parents[1]  # the short's folder
CHANNEL = HERE.parents[1]                   # <Channel>/

# ---------------- CONFIG ----------------
VERSION = "v1"
SLUG = re.sub(r"^\d{4}-\d{2}-\d{2}-", "", HERE.name)
WORDS_TS = CHANNEL / f"remotion/src/shorts/{SLUG}/words.ts"   # the SAME word times the video reads
VOICE = HERE / "voice/voice-fixed.wav"                         # after voice_qa post + voice_edit fixes
MUSIC = None                    # HERE / "music/<file>.mp3" once the owner picked it and it is licence-logged
PREMASTER = None                # HERE / f"sound/{SLUG}-{VERSION}-premaster.mov" (picture, no audio) to mux the MP4
SFX_ROOTS = {"kit": CHANNEL / "assets/sfx", "own": HERE / "sound/sfx"}   # "kit:impact/x.ogg" -> root + path
FPS, TAIL = 60, 0.45            # the composition ends TAIL s after VOICE_END (match the Remotion frame count)
MUSIC_UNDER = 21.0              # dB under the voice while it speaks (house: median 18-22, 5th pct >= 15)
MUSIC_GAP_RISE = 7.0            # dB up in gaps of 0.6 s+ (house: 6-9)
MUSIC_ACCENT = None             # ref where the music's strongest onset should land (the reveal), e.g. "wakes"
HOLE = None                     # (from_ref, to_ref): near-silent music beat before the reveal, e.g. ("and-0.1", "wakes")
PAYOFF = None                   # ref of the payoff line's first word; cues after it need "approved" in extras
SFX_PEAK_DB = -6.0              # the SFX stem never peaks above this (keeps SFX under the voice)

# ref = "word", "word#2" (2nd time it is said), seconds (4.2), or "END"; add an offset: "not-0.05", "slot#1+0.4"
# CUES: (ref, role, file, db, len or None, why[, extras])
#   role: ui | whoosh | hit (exactly one) | riser (ends on the hit) | accent | texture
#   db: gain vs the file's own peak; len: cut the file (30 ms fade); extras: {"pan": -0.3, "align": "peak",
#   "approved": "owner OK 2026-12-08"}
#   whoosh: start ~0.03 s before the move; riser: ref = the hit, it is placed so it ENDS there.
CUES = [
    # ("battery", "ui", "kit:kit/pop.ogg", -17, None, "counter pops in"),
    # ("not-0.05", "whoosh", "kit:whoosh/fs-683101-quick-woosh.ogg", -15, None, "snap zoom"),
    # ("wakes-0.03", "hit", "kit:impact/kenney-sci-lowfrequency-explosion-000.ogg", -16, 0.7, "THE hit, cut short"),
]
# BEDS: (from_ref, to_ref, file, db) - looped room tone or texture with 0.15 s fades
BEDS = [
    # (0.0, "shine", "kit:ambience/fs-329533-room-tone-in-an-apartment-livi.ogg", -32),
]
# ---------------- end of CONFIG ----------------

SR = 48000
dbg = lambda x: 10 ** (x / 20)

ts = WORDS_TS.read_text(encoding="utf-8")
assert "ESTIMATED = false" in ts, f"{WORDS_TS} must hold the real take times (words_ts.py align)"
WORDS = [(w, float(s)) for w, s in re.findall(r'w: "(.*?)", s: ([\d.]+)', ts)]
VOICE_END = float(re.search(r"VOICE_END = ([\d.]+)", ts).group(1))
FRAMES = round((VOICE_END + TAIL) * FPS)
DUR = FRAMES / FPS
N = FRAMES * SR // FPS
clean = lambda w: re.sub(r'[.,?!…:;"]+$', "", w.lower())


def at(ref):
    """Seconds for a ref: 4.2 | "END" | "word" | "word#2" | any of those + "+0.1" / "-0.05"."""
    if isinstance(ref, (int, float)):
        return float(ref)
    m = re.fullmatch(r"(.+?)(?:#(\d+))?([+-]\d*\.?\d+)?", ref.strip())
    base, nth, off = m.group(1), int(m.group(2) or 1), float(m.group(3) or 0)
    if base == "END":
        return DUR + off
    hits = [s for w, s in WORDS if clean(w) == base.lower()]
    assert len(hits) >= nth, f'"{base}" #{nth} is not in {WORDS_TS.name}'
    return hits[nth - 1] + off


def path_of(name):
    k, _, rest = name.partition(":")
    return Path(SFX_ROOTS[k]) / rest if rest and k in SFX_ROOTS else HERE / name


_cache = {}


def load(name):
    if name not in _cache:
        y, _ = librosa.load(path_of(name), sr=SR, mono=True)
        _cache[name] = (y / (np.abs(y).max() + 1e-9)).astype(np.float32)
    return _cache[name]


def cut(y, length, fade=0.03):
    y = y[: int(length * SR)].copy()
    f = min(len(y), int(fade * SR))
    y[-f:] *= np.linspace(1, 0, f, dtype=np.float32)
    return y


def put(buf, y, t, gain_db=0.0, pan=0.0):
    k = int(round(t * SR))
    if k < 0:
        y, k = y[-k:], 0
    y = y[: max(0, N - k)] * dbg(gain_db)
    buf[k:k + len(y), 0] += y * (1 - max(0, pan))
    buf[k:k + len(y), 1] += y * (1 + min(0, pan))


# ---- SFX stem + sounds.json ----
sfx = np.zeros((N, 2), np.float32)
sounds = []
for c in CUES:
    ref, role, name, gain, length, why = c[:6]
    ex = c[6] if len(c) > 6 else {}
    y = load(name)
    if length:
        y = cut(y, length)
    t = at(ref)
    start = t - len(y) / SR if role == "riser" else t - (np.argmax(np.abs(y)) / SR if ex.get("align") == "peak" else 0)
    put(sfx, y, start, gain, ex.get("pan", 0.0))
    sounds.append({"ref": ref, "t": round(t, 3), "start": round(start, 3), "role": role, "file": str(path_of(name)),
                   "db": gain, "len": length, "why": why, **({"approved": ex["approved"]} if "approved" in ex else {})})
for a_ref, b_ref, name, gain in BEDS:
    a, b = at(a_ref), at(b_ref)
    seg = np.resize(load(name), int((b - a) * SR)).copy()
    f = int(0.15 * SR)
    seg[:f] *= np.linspace(0, 1, f, dtype=np.float32)
    seg[-f:] *= np.linspace(1, 0, f, dtype=np.float32)
    put(sfx, seg, a, gain)
    sounds.append({"ref": f"{a_ref}..{b_ref}", "t": round(a, 3), "start": round(a, 3), "role": "bed",
                   "file": str(path_of(name)), "db": gain, "len": round(b - a, 3), "why": "bed"})
peak = np.abs(sfx).max()
if peak > dbg(SFX_PEAK_DB):
    sfx *= dbg(SFX_PEAK_DB) / peak
    print(f"SFX stem peaked at {20 * np.log10(peak):.1f} dBFS: turned down to {SFX_PEAK_DB} dBFS")

# ---- voice stem: peak -3 dBFS ----
v, _ = librosa.load(VOICE, sr=SR, mono=True)
v = np.pad(v, (0, max(0, N - len(v))))[:N]
v = (v / (np.abs(v).max() + 1e-9) * dbg(-3)).astype(np.float32)
voice = np.stack([v, v], 1)

# ---- music stem: accent on MUSIC_ACCENT, ducked MUSIC_UNDER dB under the voice, rises in gaps ----
music = np.zeros((N, 2), np.float32)
hole = None
if MUSIC:
    m, _ = librosa.load(MUSIC, sr=SR, mono=False)
    m = np.stack([m, m]) if m.ndim == 1 else m
    off = 0
    if MUSIC_ACCENT is not None:
        acc_t = at(MUSIC_ACCENT)
        hop = 512
        env = librosa.onset.onset_strength(y=m.mean(0), sr=SR, hop_length=hop)
        on_t = np.arange(len(env)) * hop / SR
        ok = (on_t >= acc_t) & (on_t - acc_t + DUR <= m.shape[1] / SR)
        assert ok.any(), "music too short to land its accent on MUSIC_ACCENT"
        off = int((on_t[ok][np.argmax(env[ok])] - acc_t) * SR)
    m = m.T[off:off + N].astype(np.float32)
    assert len(m) == N, f"music is {len(m) / SR:.1f}s from the offset, the short needs {DUR:.1f}s"
    H = int(0.02 * SR)
    fr = 10 * np.log10(np.convolve(v ** 2, np.ones(H) / H, "same")[::H] + 1e-12)
    mf = 10 * np.log10(np.convolve(m.mean(1) ** 2, np.ones(H) / H, "same")[::H] + 1e-12)
    act = np.convolve((fr > -40).astype(np.float32), np.ones(31), "same") > 0  # voice, widened 0.3 s each side
    lv = np.median(fr[fr > -40])  # voice level while speaking (20 ms RMS)
    sp = (fr > -40).astype(np.float64)  # follow the voice's local level (1 s), so quiet lines get quieter music
    num = np.convolve(10 ** (fr / 10) * sp, np.ones(50), "same")
    den = np.convolve(sp, np.ones(50), "same")
    lv_t = np.where(den > 0, 10 * np.log10(num / np.maximum(den, 1) + 1e-12), lv)
    # the music's own level, smoothed over 1 s, so a loud passage in the track is turned down too
    lm = 10 * np.log10(np.convolve(10 ** (mf / 10), np.ones(50) / 50, "same") + 1e-12)
    x = np.zeros(len(act), np.float32)  # 1 = ducked; attack ~0.1 s, release ~0.5 s per 20 ms hop
    for i in range(1, len(act)):
        x[i] = x[i - 1] + (act[i] - x[i - 1]) * (0.22 if act[i] > x[i - 1] else 0.04)
    g_db = (lv_t - MUSIC_UNDER - lm) + MUSIC_GAP_RISE * (1 - x)
    g = np.interp(np.arange(N), np.arange(len(x)) * H, dbg(g_db)).astype(np.float32)
    tm = np.arange(N) / SR
    if HOLE:
        h0, h1 = at(HOLE[0]), at(HOLE[1])
        g *= np.clip(np.maximum((h0 - tm) / 0.25, (tm - h1 + 0.05) / 0.1), 0.08, 1).astype(np.float32)
        hole = (h0, h1)
    g *= np.clip(np.minimum(tm / 0.6, (DUR - tm) / 1.2), 0, 1).astype(np.float32)
    music = m * g[:, None]
    print(f"music from {off / SR:.2f}s, voice {lv:.1f} dB, music held at {lv - MUSIC_UNDER:.1f} dB under speech")

# ---- mix to -3 dBFS peak; the stems get the same gain so mix_qa measures what you hear ----
mix = voice + sfx + music
k = dbg(-3) / (np.abs(mix).max() + 1e-9)
SOUND = HERE / "sound"
for nm, y in [("voice", voice), ("sfx", sfx), ("music", music), (f"mix-{VERSION}", mix)]:
    sf.write(SOUND / f"{nm}.wav", y * k, SR, subtype="PCM_24")
(SOUND / "sounds.json").write_text(json.dumps({"words_ts": str(WORDS_TS), "cues": sounds}, indent=1), encoding="utf-8")
print(f"wrote stems + mix-{VERSION}.wav ({DUR:.3f}s, {len(CUES)} cues, {len(BEDS)} beds)")


# ---- master: two-pass loudnorm to -14 LUFS / TP -1.5 dBTP, linear only (no pumping) ----
def loudnorm_json(src, af):
    err = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(src), "-af", af, "-f", "null", "-"],
                         capture_output=True, text=True, errors="replace").stderr
    return json.loads(err[err.rfind("{"):err.rfind("}") + 1])


def master(src, dst, I=-14.0, TP=-1.5, LRA=7.0):
    pre, margin = "", 0.5
    for _ in range(4):
        p1 = loudnorm_json(src, f"{pre}loudnorm=I={I}:TP={TP}:LRA={LRA}:print_format=json")
        gain = I - float(p1["input_i"])
        if float(p1["input_tp"]) + gain <= TP:
            break  # a plain gain fits under TP, so loudnorm stays linear (no pumping)
        lim = TP - gain - margin  # limit the peaks first so the gain fits; tighter on each retry
        pre, margin = f"alimiter=limit={dbg(lim):.4f}:level=false:attack=5:release=60,", margin + 0.5
        print(f"peaks too high for a linear gain of {gain:+.1f} dB: limiting at {lim:.1f} dBFS first")
    else:
        sys.exit("could not reach a linear master in 4 tries: the mix has too much peak; lower the loudest cues")
    af = (f"{pre}loudnorm=I={I}:TP={TP}:LRA={LRA}:measured_I={p1['input_i']}:measured_TP={p1['input_tp']}:"
          f"measured_LRA={p1['input_lra']}:measured_thresh={p1['input_thresh']}:offset={p1['target_offset']}:"
          f"linear=true:print_format=json,aresample={SR}")
    err = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-y", "-i", str(src), "-af", af, "-c:a", "pcm_s24le",
                          str(dst)], capture_output=True, text=True, errors="replace").stderr
    p2 = json.loads(err[err.rfind("{"):err.rfind("}") + 1])
    assert p2.get("normalization_type") == "linear", f"loudnorm fell back to {p2.get('normalization_type')}"
    print(f"master-{VERSION}.wav: {p1['input_i']} -> {p2['output_i']} LUFS, TP {p2['output_tp']} dBTP (linear)")


master(SOUND / f"mix-{VERSION}.wav", SOUND / f"master-{VERSION}.wav")

# ---- mux (picture copied, AAC 320k 48 kHz) ----
mp4 = HERE / "export" / f"{SLUG}-{VERSION}.mp4"
if PREMASTER:
    if mp4.exists():
        print(f"{mp4.name} exists: never overwrite a version. Raise VERSION for a new one.")
    else:
        vdur = float(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                     "stream=duration", "-of", "default=nw=1:nk=1", str(PREMASTER)],
                                    capture_output=True, text=True, check=True).stdout.split()[0])
        if abs(vdur - DUR) > 1 / FPS:
            print(f"WARNING: the picture is {vdur:.3f}s, the mix {DUR:.3f}s. Match FPS/TAIL to the composition.")
        mp4.parent.mkdir(exist_ok=True)
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(PREMASTER), "-i", str(SOUND / f"master-{VERSION}.wav"),
                        "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac", "-b:a", "320k", "-ar", "48000",
                        "-t", f"{vdur:.3f}", "-movflags", "+faststart", str(mp4)], check=True)
        print(f"wrote {mp4}")

# ---- gate ----
assert os.environ.get("SHORTS_KIT"), "set SHORTS_KIT (the kit root) so mix_qa.py can run"
qa = Path(os.environ["SHORTS_KIT"]) / "tools" / "mix_qa.py"
args = ["stems", str(SOUND / "voice.wav"), str(SOUND / "sfx.wav"), str(SOUND / "music.wav"),
        "--sounds", str(SOUND / "sounds.json"), "--mix", str(SOUND / f"mix-{VERSION}.wav")]
args += ["--hole", f"{hole[0]:.2f}-{hole[1]:.2f}"] if hole else []
args += ["--payoff", f"{at(PAYOFF):.2f}"] if PAYOFF else []
rc = subprocess.run([sys.executable, "-I", str(qa)] + args).returncode
if PREMASTER and mp4.exists():
    rc |= subprocess.run([sys.executable, "-I", str(qa), "final", str(mp4)]
                         + (["--hole", f"{hole[0]:.2f}-{hole[1]:.2f}"] if hole else [])).returncode
sys.exit(rc)
