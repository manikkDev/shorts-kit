"""Mix gate for a short. The agent cannot hear, so every sound rule is measured here.
venv: audio (numpy; librosa optional, only for the A/V sync check). Every file is decoded with ffmpeg.

  python -I mix_qa.py stems <voice.wav> <sfx.wav> <music.wav> [--sounds sounds.json] [--mix mix.wav]
                            [--hole A-B] [--payoff T]
  python -I mix_qa.py final <final.mp4> [--hole A-B]
  python -I mix_qa.py tail <sfx file> [--len S] [--role hit|ui|whoosh|riser] [--gap S]
  python -I mix_qa.py selftest

stems   music under voice, SFX under voice, SFX at each line onset, dead air, per-cue tail and next-line checks
        (needs --sounds), one hit, cue density, no cue on the payoff line, A/V sync (librosa), clipping and DC (--mix).
final   length, audio start and duration vs video, integrated loudness, true peak, LRA, mono fold-down, dead air,
        and the 5 loudest moments for the owner's headphones.
tail    time to peak and loud end of one SFX file (the "no swell" rule), for picking palette sounds.
--hole A-B  the one planned near-silent beat (seconds), not counted as dead air.
--payoff T  the start of the payoff line; a cue after T fails unless its sounds.json entry has "approved": true.
sounds.json: {"cues": [{"t": 4.31, "start": 4.29, "file": "...", "len": 0.7, "role": "hit", "db": -16,
              "ref": "wakes", "why": "..."}]}  (t = sync time, start = where the file starts; relative files are
              read from the sounds.json folder). mix_short.py writes it.
Prints PASS / WARN / FAIL per check with times. Exit 1 on any FAIL. Numbers: references/house-numbers.md.
"""
import json
import os
import re
import subprocess
import sys

import numpy as np

SR = 48000
# house-numbers.md, Audio + Format (tune after 3 shorts; see BACKLOG.md)
VOICE_ACT = -40.0          # dBFS: voice counts as speaking above this (400 ms RMS)
VMR_P5, VMR_MED = 15.0, (18.0, 22.0)
SFX_UNDER, NEXT_LINE, AUDIBLE = 10.0, 12.0, 20.0
DEAD_DB, DEAD_S = -50.0, 0.8
LUFS, LUFS_TOL, TP_MAX, LRA = -14.0, 0.5, -1.0, (3.0, 6.0)
MONO_LU, MAX_LEN, AV_TOL = 1.5, 59.5, 0.021
TAIL_PEAK, RISER_END, TAIL_GAP, SYNC = 0.25, 0.05, 0.15, 0.017
CUE_EVERY = 1.5            # at most one cue per 1.5 s on average
# FAIL only for a real swell (the bay-hit boom: peak ~2 s in, loud ~2 s onto the next line); shorter overlaps are
# WARN + LISTEN, because the owner approved swooshes that peak 0.55-1.25 s late (bank-card short, 2026-12-07)
SWELL_TTP, LONG_TAIL, LONG_OVER = 1.5, 1.0, 1.0

RES = []


def say(status, name, detail=""):
    RES.append(status)
    print(f"{status:<5} {name}: {detail}")


def load(path, sr=SR):
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", path, "-vn", "-ac", "1", "-ar", str(sr),
                          "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()


def db_frames(y, sr=SR, win=0.4, hop=0.1):
    """RMS dBFS per 400 ms window, 100 ms hop (unweighted: fine for stem-vs-stem ratios)."""
    h, w = int(hop * sr), int(win * sr)
    c = np.concatenate([[0.0], np.cumsum(y.astype(np.float64) ** 2)])
    idx = np.arange(0, max(1, len(y) - w), h)
    return 10 * np.log10((c[np.minimum(idx + w, len(y))] - c[idx]) / w + 1e-12), hop


def ranges(mask, hop):
    d = np.diff(np.concatenate([[0], mask.astype(int), [0]]))
    return [(a * hop, b * hop) for a, b in zip(np.nonzero(d == 1)[0], np.nonzero(d == -1)[0])]


def fmt(rs, n=6):
    s = ", ".join(f"{a:.1f}-{b:.1f}s" for a, b in rs[:n])
    return s + (f" (+{len(rs) - n} more)" if len(rs) > n else "")


def tail_check(y, sr=SR, win=0.05):
    """(time to the loudest 50 ms, end of the part within 20 dB of it) in seconds."""
    h = int(win * sr)
    n = max(1, len(y) // h)
    y = np.pad(y, (0, max(0, n * h - len(y))))
    d = 20 * np.log10(np.sqrt((y[: n * h].reshape(n, h) ** 2).mean(1)) + 1e-9)
    pk = int(np.argmax(d))
    loud = np.nonzero(d > d[pk] - 20)[0]
    return pk * win, (loud[-1] + 1) * win


def cut(y, length, fade=0.03):
    if length:
        y = y[: int(length * SR)].copy()
        f = min(len(y), int(fade * SR))
        y[-f:] *= np.linspace(1, 0, f, dtype=np.float32)
    return y


def dead_air(mix_db, hop, hole, label):
    bad = []
    for a, b in ranges(mix_db < DEAD_DB, hop):
        over = max(0.0, min(b, hole[1]) - max(a, hole[0])) if hole else 0.0
        if b - a - over >= DEAD_S:
            bad.append((a, b))
    say("FAIL" if bad else "PASS", f"dead air ({label})",
        f"gaps of {DEAD_S}s+ below {DEAD_DB:.0f} dBFS at {fmt(bad)}" if bad else f"none of {DEAD_S}s+ below {DEAD_DB:.0f} dBFS")


# ---------- stems ----------
def check_stems(voice, sfx, music, sounds=None, hole=None, payoff=None, mix=None, sounds_dir="."):
    v, hop = db_frames(voice)
    s, _ = db_frames(sfx)
    m, _ = db_frames(music)
    n = min(len(v), len(s), len(m))
    v, s, m = v[:n], s[:n], m[:n]
    act = v > VOICE_ACT
    # "while it speaks" = windows within 6 dB of the median speech level; a 400 ms window that only grazes the
    # start or end of a line would otherwise read as a loud SFX or music bed (measured on the bank-card stems)
    core = act & (v > np.median(v[act]) - 6) if act.any() else act

    vmr = (v - m)[core]
    if vmr.size:
        p5, med = np.percentile(vmr, 5), np.median(vmr)
        worst = ranges(core & (v - m < VMR_P5), hop)
        st = "FAIL" if p5 < VMR_P5 else "WARN" if not VMR_MED[0] <= med <= VMR_MED[1] else "PASS"
        say(st, "music under voice", f"median {med:.1f} dB (want {VMR_MED[0]:.0f}-{VMR_MED[1]:.0f}), 5th pct {p5:.1f} dB "
            f"(want >= {VMR_P5:.0f})" + (f"; closer than {VMR_P5:.0f} dB at {fmt(worst)}" if worst and st != "PASS" else ""))
    else:
        say("FAIL", "music under voice", "no voice found above -40 dBFS")

    bad = ranges(core & (s > v - SFX_UNDER), hop)
    long_ = [r for r in bad if r[1] - r[0] >= LONG_OVER]
    say("FAIL" if long_ else "WARN" if bad else "PASS", "SFX under voice",
        f"within {SFX_UNDER:.0f} dB of the voice at {fmt(long_ or bad)}" + (" (LISTEN)" if bad and not long_ else "")
        if bad else f">= {SFX_UNDER:.0f} dB under while it speaks")

    fails, warns = [], []
    for i in [i for i in range(3, n) if act[i] and not act[i - 3:i].any()]:  # each line onset (after 0.3 s+ quiet)
        k = min(n, i + 5)
        if s[i:k].max() > v[i:k].max() - NEXT_LINE:
            # loud already 0.5 s before the line = a swell carried onto it (FAIL); a fresh hit on the word = LISTEN
            (fails if s[max(0, i - 5):i].max() > v[i:k].max() - NEXT_LINE else warns).append(
                f"{i * hop:.1f}s ({v[i:k].max() - s[i:k].max():.1f} dB under)")
        elif s[i:k].max() > s[max(0, i - 5):i].max() + 1 and s[i:k].max() > v[i:k].max() - AUDIBLE:
            warns.append(f"{i * hop:.1f}s")
    say("FAIL" if fails else "WARN" if warns else "PASS", "SFX at line onsets",
        (f"loud onto the line at {', '.join(fails)}" if fails else "") +
        (f"{'; ' if fails else ''}audible SFX at the line start at {', '.join(warns)} (LISTEN)" if warns else "")
        or f">= {NEXT_LINE:.0f} dB under and not swelling at every line onset")

    mix_db = 10 * np.log10(10 ** (v / 10) + 10 ** (s / 10) + 10 ** (m / 10))
    dead_air(mix_db, hop, hole, "stems")

    if sounds:
        check_cues(sounds, voice, sfx, payoff, sounds_dir)
    if mix is not None:
        clip = int((np.abs(mix) >= 0.999).sum())
        dc = float(abs(mix.mean()))
        say("FAIL" if clip else "PASS", "clipping", f"{clip} samples at full scale")
        say("WARN" if dc > 0.001 else "PASS", "DC offset", f"{dc * 100:.3f} % (want < 0.1 %)")


def voice_line_onsets(voice, quiet=0.3):
    """Times where the voice starts after quiet+ seconds below VOICE_ACT (20 ms hops)."""
    d, hop = db_frames(voice, win=0.02, hop=0.02)
    act = d > VOICE_ACT
    k = int(quiet / hop)
    return [i * hop for i in range(1, len(act)) if act[i] and not act[max(0, i - k):i].any()]


def check_cues(sounds, voice, sfx, payoff, base):
    cues = [c for c in sounds["cues"] if c.get("role") != "bed"]
    onsets = voice_line_onsets(voice)
    fails, warns, ok = [], [], 0
    for c in cues:
        path = os.path.join(base, c["file"])
        y = cut(load(path), c.get("len"))
        ttp, loud_end = tail_check(y)
        start = c.get("start", c["t"])
        name = f"{os.path.basename(c['file'])} @ {c['t']:.2f}s"
        if c.get("role") == "riser":
            if len(y) / SR - (ttp + 0.05) > RISER_END:
                fails.append(f"{name}: riser peaks at {ttp:.2f}s, not at its cut ({len(y) / SR:.2f}s)")
                continue
        elif c.get("role") in ("hit", "ui", "whoosh") and ttp > TAIL_PEAK:
            (fails if ttp > SWELL_TTP else warns).append(
                f"{name}: peaks {ttp:.2f}s after it starts ({'swell' if ttp > SWELL_TTP else 'late peak'}; want <= "
                f"{TAIL_PEAK}s for {c['role']}): use a faster file, or align it by its peak")
            continue
        nxt = [o for o in onsets if o > start + TAIL_PEAK]
        if nxt and start + loud_end > nxt[0] - TAIL_GAP:
            over = start + loud_end - nxt[0]
            (fails if over > LONG_TAIL else warns).append(
                f"{name}: loud until {start + loud_end:.2f}s, next line at {nxt[0]:.2f}s (needs {TAIL_GAP}s clear"
                f"{'; boom carried onto the line' if over > LONG_TAIL else ''}): cut it with len, swap it or move it")
            continue
        ok += 1
    say("FAIL" if fails else "WARN" if warns else "PASS", "SFX tail + next line",
        f"{ok}/{len(cues)} cues clear" + "".join(f"\n        - {f}" for f in fails)
        + "".join(f"\n        - LISTEN {f}" for f in warns))

    hits = [c for c in cues if c.get("role") == "hit"]
    say("PASS" if len(hits) == 1 else "WARN", "one hit", f"{len(hits)} cue(s) with role hit (want exactly 1)")
    dur = len(voice) / SR
    say("WARN" if len(cues) > dur / CUE_EVERY else "PASS", "cue density",
        f"{len(cues)} cues in {dur:.1f}s (max about {dur / CUE_EVERY:.0f}: fewer, designed sounds)")
    if payoff is not None:
        late = [f"{os.path.basename(c['file'])} @ {c['t']:.2f}s" for c in cues if c["t"] >= payoff and not c.get("approved")]
        say("FAIL" if late else "PASS", "payoff line",
            f"cues on the payoff line without owner approval: {', '.join(late)}" if late
            else f"no unapproved cue after {payoff:.2f}s")
    try:
        import librosa
    except ImportError:
        say("WARN", "A/V sync", "librosa not installed: not checked")
        return
    det = librosa.onset.onset_detect(y=sfx, sr=SR, units="time", backtrack=True)
    miss = [c for c in cues if c.get("role") in ("ui", "hit", "whoosh") and
            not (det.size and np.abs(det - c.get("start", c["t"])).min() <= SYNC)]
    say("WARN" if miss else "PASS", "A/V sync",
        f"{len(miss)} cue(s) with no SFX onset within {SYNC * 1000:.0f} ms: "
        + ", ".join(f"{c['t']:.2f}s" for c in miss[:8]) + " (soft sounds are often missed: check those frames)"
        if miss else f"every ui/hit/whoosh onset within {SYNC * 1000:.0f} ms")


# ---------- final MP4 ----------
def ebur128(path, mono=False):
    cmd = ["ffmpeg", "-nostdin", "-hide_banner", "-nostats", "-i", path, "-vn"] + (["-ac", "1"] if mono else []) + \
          ["-af", "ebur128=peak=true:framelog=quiet", "-f", "null", "-"]
    err = subprocess.run(cmd, capture_output=True, text=True, errors="replace").stderr
    summ = err[err.rfind("Summary:"):]
    get = lambda pat: float(re.search(pat, summ, re.S).group(1))
    return get(r"I:\s+(-?[\d.]+) LUFS"), get(r"LRA:\s+(-?[\d.]+) LU"), get(r"True peak:.*?Peak:\s+(-?[\d.inf]+) dBFS")


def check_final(path, hole=None):
    pr = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,start_time,duration",
                         "-of", "json", path], capture_output=True, text=True, check=True).stdout
    st = {s["codec_type"]: s for s in json.loads(pr)["streams"]}
    if "audio" not in st:
        say("FAIL", "audio stream", "none")
        return
    vd, ad, a0 = float(st["video"]["duration"]), float(st["audio"]["duration"]), float(st["audio"]["start_time"])
    say("FAIL" if vd > MAX_LEN else "PASS", "length", f"{vd:.2f}s (max {MAX_LEN}s)")
    off = abs(ad - vd)  # a few AAC frames over is common after a mux and inaudible; more than 0.1 s is a real offset
    say("FAIL" if abs(a0) > 0.001 or off > 0.1 else "WARN" if off > AV_TOL else "PASS", "audio vs video",
        f"audio starts {a0:.3f}s, audio {ad:.3f}s vs video {vd:.3f}s (want 0 and within {AV_TOL * 1000:.0f} ms; "
        f"mux with -t = picture length)")
    i, lra, tp = ebur128(path)
    say("FAIL" if abs(i - LUFS) > LUFS_TOL else "PASS", "loudness", f"{i:.1f} LUFS (want {LUFS:.0f} +/-{LUFS_TOL})")
    say("FAIL" if tp > TP_MAX else "PASS", "true peak", f"{tp:.1f} dBTP (want <= {TP_MAX})")
    say("PASS" if LRA[0] <= lra <= LRA[1] else "WARN", "LRA", f"{lra:.1f} LU (want {LRA[0]:.0f}-{LRA[1]:.0f})")
    im, _, _ = ebur128(path, mono=True)
    say("PASS" if abs(im - i) <= MONO_LU else "WARN", "mono fold-down", f"{im - i:+.1f} LU vs stereo (want within {MONO_LU})")
    y = load(path)
    d, hop = db_frames(y)
    dead_air(d, hop, hole, "final")
    order, picked = np.argsort(d)[::-1], []
    for k in order:
        if all(abs(k - p) * hop >= 2.0 for p in picked):
            picked.append(k)
        if len(picked) == 5:
            break
    print("LISTEN loudest moments: " + ", ".join(f"{k * hop:.1f}s ({d[k]:.1f} dBFS)" for k in sorted(picked)))


def check_tail(path, length=None, role="hit", gap=None):
    y = cut(load(path), length)
    ttp, loud_end = tail_check(y)
    if role == "riser":
        ok = len(y) / SR - (ttp + 0.05) <= RISER_END
    else:
        ok = ttp <= TAIL_PEAK
    say("PASS" if ok else "FAIL", f"tail {os.path.basename(path)}",
        f"{len(y) / SR:.2f}s long, peak at {ttp:.2f}s, loud until {loud_end:.2f}s ({role})")
    if gap is not None:
        say("PASS" if loud_end <= gap - TAIL_GAP else "FAIL", "fits the gap",
            f"loud until {loud_end:.2f}s, next line {gap:.2f}s after its start (needs {TAIL_GAP}s clear)")


# ---------- self-test ----------
def selftest():
    rng = np.random.default_rng(1)
    t = np.arange(int(10 * SR)) / SR
    speech = ((t > 0.1) & (t < 4.0)) | ((t > 5.0) & (t < 9.5))
    voice = (rng.standard_normal(t.size) * 0.1 * (0.6 + 0.4 * np.sin(2 * np.pi * 4 * t) ** 2) * speech).astype(np.float32)
    music = (rng.standard_normal(t.size) * 0.1 * 10 ** (-21 / 20)).astype(np.float32)
    sfx = np.zeros_like(voice)
    sfx[int(4.3 * SR):int(4.4 * SR)] = (rng.standard_normal(int(0.1 * SR)) * 0.02).astype(np.float32)
    global RES
    RES = []
    check_stems(voice, sfx, music)
    assert "FAIL" not in RES, RES
    swell = np.clip((t - 3.2) / 1.8, 0, 1) * ((t > 3.2) & (t < 6.0)) * 0.08
    RES = []
    check_stems(voice, sfx + (rng.standard_normal(t.size) * swell).astype(np.float32), music)
    assert RES[2] == "FAIL", RES  # SFX loud onto the line at 5 s (the swelling-boom rule)
    RES = []
    print("selftest OK")


def main():
    a = sys.argv[1:]
    opt = {}
    for k in ("--sounds", "--mix", "--hole", "--payoff", "--len", "--role", "--gap"):
        if k in a:
            i = a.index(k)
            opt[k] = a[i + 1]
            del a[i:i + 2]
    hole = tuple(float(x) for x in opt["--hole"].split("-")) if "--hole" in opt else None
    if a[:1] == ["stems"] and len(a) == 4:
        sounds = json.load(open(opt["--sounds"], encoding="utf-8")) if "--sounds" in opt else None
        base = os.path.dirname(os.path.abspath(opt["--sounds"])) if sounds else "."
        check_stems(load(a[1]), load(a[2]), load(a[3]), sounds, hole,
                    float(opt["--payoff"]) if "--payoff" in opt else None,
                    load(opt["--mix"]) if "--mix" in opt else None, base)
    elif a[:1] == ["final"] and len(a) == 2:
        check_final(a[1], hole)
    elif a[:1] == ["tail"] and len(a) == 2:
        check_tail(a[1], float(opt["--len"]) if "--len" in opt else None, opt.get("--role", "hit"),
                   float(opt["--gap"]) if "--gap" in opt else None)
    elif a[:1] == ["selftest"]:
        selftest()
    else:
        print(__doc__)
        sys.exit(0 if a[:1] in (["-h"], ["--help"]) else 2)
    fails = RES.count("FAIL")
    if a[:1] != ["selftest"]:
        print(f"RESULT: {'FAIL' if fails else 'PASS'} ({fails} fail, {RES.count('WARN')} warn)")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
