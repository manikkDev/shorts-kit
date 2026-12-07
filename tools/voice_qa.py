"""Voice gate for a short. Two checks, so no ElevenLabs credits are wasted.
venv: audio (numpy; needs ffmpeg on PATH)

  pre   python voice_qa.py pre  <script.voice.txt>
        Free. Run BEFORE generating. Fails on anything that often breaks a take
        (digits, symbols, banned or misspelled tags, <break>, too many words).
  post  python voice_qa.py post <script.voice.txt> <take.mp3> <take.transcript.json> [--min 52 --max 60]
        Run AFTER the take is transcribed with tools/transcribe.py (through tools/safe_run.py).
        Compares the take with the script and sorts every problem into:
          RETAKE    costs credits: wrong / missing / extra words, a tag read aloud, clipping
          POST-FIX  free, fixed in the edit: pauses too long or too short, silence at start / end
          LISTEN    check by ear: unsure words, a line much faster / slower / louder / quieter
        Writes <take>.qa.md next to the take. Exit 0 = no retake needed, 1 = retake needed.

The script file has one spoken line per text line, with ElevenLabs audio tags in [brackets].
"""
import json, re, subprocess, sys, pathlib, difflib
import numpy as np

OFTEN = {"curious", "slowly", "quietly", "softly", "thoughtful", "cautiously", "warmly"}
PAUSE_TAGS = {"short pause", "pause", "long pause"}
ONCE = {"dramatically", "whispers", "awe", "surprised", "exhales", "exhales sharply", "chuckles"}
NEVER = {"shouting", "booming", "laughs", "laughs harder", "starts laughing", "giggles", "sarcastic",
         "mischievously", "excited", "beat", "music", "dramatic music", "applause", "clapping", "gunshot",
         "explosion", "singing", "sings", "woo"}
SLOW_TAGS = {"slowly", "thoughtful", "cautiously", "quietly", "softly", "whispers"}
QUIET_TAGS = {"quietly", "softly", "whispers"}
ACRONYMS = {"GPS", "NASA", "AI", "USB", "CPU", "GPU", "LED", "ID", "OK", "TV", "WIFI", "5G", "4G"}
NUMBER_WORDS = set("""zero oh one two three four five six seven eight nine ten eleven twelve thirteen fourteen
 fifteen sixteen seventeen eighteen nineteen twenty thirty forty fifty sixty seventy eighty ninety hundred
 thousand million billion""".split())
PUNCT = ".,?!…:;—"


# ---------- script parsing ----------
def parse_script(text):
    """-> lines (list of dicts) and tokens (normalised words with pause info), numbers collapsed to '#'."""
    lines, tokens = [], []
    for raw in [l.strip() for l in text.splitlines()]:
        if not raw:
            continue
        li = len(lines)
        line = {"text": raw, "tags": [], "words": 0}
        lines.append(line)
        for m in re.finditer(r"\[([^\]]+)\]|[^\s\[\]]+", raw):
            if m.group(1) is not None:
                tag = m.group(1).strip().lower()
                line["tags"].append(tag)
                if tag in PAUSE_TAGS and tokens:
                    tokens[-1]["after"] = "long" if tag == "long pause" else "planned"
                continue
            chunk = m.group(0)
            core = chunk.strip(PUNCT + "\"'“”‘’()").replace("...", "")
            trail = chunk[len(chunk.rstrip(PUNCT + "\"'“”’)")):]
            if "..." in chunk:
                trail += "…"
            if not core:
                if tokens and "…" in chunk:
                    tokens[-1]["after"] = "planned"
                continue
            line["words"] += 1
            parts = [p for p in re.split(r"[-–]", norm(core)) if p]
            for p in parts:
                tokens.append({"w": p, "line": li, "after": None})
            if tokens:
                t = tokens[-1]
                if "…" in trail:
                    t["after"] = t["after"] or "planned"
                elif any(c in trail for c in ".?!"):
                    t["after"] = t["after"] or "sentence"
                elif any(c in trail for c in ",:;—"):
                    t["after"] = t["after"] or "comma"
        if tokens and tokens[-1]["line"] == li:
            tokens[-1]["after"] = tokens[-1]["after"] or "sentence"
    return lines, collapse_numbers(tokens)


def norm(w):
    w = w.lower().replace("’", "'").replace("metre", "meter")
    return re.sub(r"[^a-z0-9'\-–]", "", w)


def is_num(w):
    return any(c.isdigit() for c in w) or w in NUMBER_WORDS


def collapse_numbers(tokens):
    out = []
    for t in tokens:
        if is_num(t["w"]):
            t = dict(t, w="#")
            if out and out[-1]["w"] == "#" and out[-1]["after"] is None:
                t["line"] = out[-1].get("line")
                t["start"] = out[-1].get("start", t.get("start"))
                t["prob"] = min(out[-1].get("prob", 1), t.get("prob", 1))
                out[-1] = t
                continue
        out.append(t)
    return out


# ---------- pre check ----------
def pre(script_path):
    text = pathlib.Path(script_path).read_text(encoding="utf-8")
    lines, _ = parse_script(text)
    errors, warns = [], []
    spoken = re.sub(r"\[[^\]]*\]", " ", text)
    words = len(spoken.split())
    tags = [t for l in lines for t in l["tags"]]

    if "<break" in text:
        errors.append("<break> tags do not work on v4. Use [pause] or an ellipsis.")
    for i, l in enumerate(lines, 1):
        body = re.sub(r"\[[^\]]*\]", " ", l["text"])
        if re.search(r"\d", body):
            errors.append(f"line {i}: digits {re.findall(r'[0-9][0-9,.]*', body)}. Write numbers as words.")
        sym = set(re.findall(r"[%µ/+=&°^×$#@*<>_|~]", body))
        if sym:
            errors.append(f"line {i}: symbols {sorted(sym)}. Write them as words.")
        if "!" in body:
            warns.append(f"line {i}: '!' makes Declan sound forced.")
        n = len(body.split())
        if n > 14:
            warns.append(f"line {i}: {n} words in one line. Split it (sentences of 12 words or less).")
        for s in re.split(r"[.?!…]+", body):
            if len(s.split()) > 12:
                warns.append(f"line {i}: sentence of {len(s.split())} words: \"{s.strip()[:60]}\"")
        moods = [t for t in l["tags"] if t not in PAUSE_TAGS]
        if len(moods) > 1:
            warns.append(f"line {i}: {len(moods)} mood tags {moods}. Use one mood change per line.")
    for t in tags:
        if t in NEVER:
            errors.append(f"tag [{t}] is on the never list.")
        elif "-" in t:
            errors.append(f"tag [{t}] has a hyphen. Use plain words.")
        elif t not in OFTEN | PAUSE_TAGS | ONCE:
            warns.append(f"tag [{t}] is not in our tested palette. Check the spelling or test it first.")
    for t in ONCE:
        if tags.count(t) > 1:
            errors.append(f"tag [{t}] used {tags.count(t)} times. Once per short at most.")
    if not 4 <= len(tags) <= 10:
        warns.append(f"{len(tags)} tags. Aim for 6-10 per short.")
    ell = text.count("…") + text.count("...")
    if ell > 4:
        warns.append(f"{ell} ellipses. Use 4 at most.")
    caps = [w for w in re.findall(r"\b[A-Z]{2,}\b", spoken) if w not in ACRONYMS]
    if len(caps) > 2:
        warns.append(f"CAPS words {caps}. Use 1-2 per short.")
    if not 120 <= words <= 133:  # Declan measured 135 wpm with pauses (GPS v3 take)
        warns.append(f"{words} words is about {words / 135 * 60:.0f} s. Aim for 120-133 words (54-59 s).")

    report = [f"PRE-CHECK {script_path}",
              f"  lines {len(lines)}, words {words} (about {words / 135 * 60:.0f} s at Declan's 135 wpm), "
              f"tags {len(tags)}, credits for one take about {len(text.strip())}"]
    report += [f"  ERROR  {e}" for e in errors] + [f"  WARN   {w}" for w in warns]
    report.append("  RESULT: " + ("FIX the errors before spending credits." if errors else
                                  "OK to generate." + (" Read the warnings first." if warns else "")))
    print("\n".join(report))
    return 1 if errors else 0


# ---------- post check ----------
def load_audio(path):
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", path, "-vn", "-ac", "1", "-ar", "44100",
                          "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32), 44100


def frame_db(a, sr, hop=0.01):
    n = int(sr * hop)
    f = a[: len(a) // n * n].reshape(-1, n)
    return 20 * np.log10(np.sqrt((f ** 2).mean(1)) + 1e-9), hop


def silences(db, hop, thr, min_len=0.2):
    quiet = db < thr
    out, start = [], None
    for i, q in enumerate(np.append(quiet, False)):
        if q and start is None:
            start = i
        elif not q and start is not None:
            if (i - start) * hop >= min_len:
                out.append((start * hop, i * hop))
            start = None
    return out


def assign_silences(sil, bnd, kinds, skip=0.6, mid_phrase=0.15, share=0.15):
    """Match silences to word boundaries in time order (dynamic programming).
    Cost = distance from the silence to the boundary, + mid_phrase if the script has no break there,
    + share if a second silence uses the same boundary, or skip if it matches nothing.
    Returns {silence index: boundary index}."""
    n, m = len(sil), len(bnd)
    if not n or not m:
        return {}

    def dist(i, j):
        (s0, s1), (b0, b1) = sil[i], bnd[j]
        return max(b0 - s1, s0 - b1, 0.0) + (mid_phrase if kinds[j] is None else 0.0)

    INF = float("inf")
    # g[k+1] = best cost so far with the last matched boundary k (g[0] = nothing matched yet)
    g, back = [0.0] + [INF] * m, []
    for i in range(n):
        new, how = [x + skip for x in g], [("skip", k) for k in range(m + 1)]
        best, arg = INF, None
        for k in range(m):  # match silence i to boundary k: come from any last boundary < k, or share k
            if g[k] < best:
                best, arg = g[k], k
            d = dist(i, k)
            if best + d < new[k + 1]:
                new[k + 1], how[k + 1] = best + d, ("match", arg)
            if g[k + 1] + share + d < new[k + 1]:
                new[k + 1], how[k + 1] = g[k + 1] + share + d, ("match", k + 1)
        g = new
        back.append(how)
    k, out = min(range(m + 1), key=lambda x: g[x]), {}
    for i in range(n - 1, -1, -1):
        kind, prev = back[i][k]
        if kind == "match":
            out[i] = k - 1
        k = prev
    return out


def post(script_path, audio_path, transcript_path, dmin=52.0, dmax=60.0):
    lines, stoks = parse_script(pathlib.Path(script_path).read_text(encoding="utf-8"))
    tr = json.loads(pathlib.Path(transcript_path).read_text(encoding="utf-8"))
    ttoks = []
    for s in tr["segments"]:
        for w in s["words"]:
            for p in [p for p in re.split(r"[-–]", norm(w["word"])) if p]:
                ttoks.append({"w": p, "start": w["start"], "end": w["end"], "prob": w["prob"], "after": None})
    ttoks = collapse_numbers(ttoks)  # a merged number run keeps the first start and the last end

    a, sr = load_audio(audio_path)
    dur = len(a) / sr
    db, hop = frame_db(a, sr)
    loud = np.percentile(db, 95)
    thr = max(loud - 35, -60)
    sil = silences(db, hop, thr)
    voiced = np.where(db >= thr)[0]
    first, last = (voiced[0] * hop, voiced[-1] * hop) if len(voiced) else (0, dur)

    retake, fix, listen = [], [], []

    # 1. words: the script is the truth, Whisper gives the times
    sm = difflib.SequenceMatcher(a=[t["w"] for t in stoks], b=[t["w"] for t in ttoks], autojunk=False)
    s2t = {}
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal" or (op == "replace" and i2 - i1 == j2 - j1):
            for k in range(i2 - i1):
                s2t[i1 + k] = j1 + k
        if op == "equal":
            continue
        heard = " ".join(t["w"] for t in ttoks[j1:j2]).replace("#", "(number)") or "-"
        want = " ".join(t["w"] for t in stoks[i1:i2]).replace("#", "(number)") or "-"
        at = ttoks[min(j1, len(ttoks) - 1)]["start"] if ttoks else 0
        line = stoks[min(i1, len(stoks) - 1)]["line"] + 1
        tag_read = [w for w in heard.split() if w in {x for t in OFTEN | ONCE | PAUSE_TAGS for x in t.split()}
                    and w not in want.split()]
        msg = f"line {line} at {at:.2f}s: script \"{want}\" / heard \"{heard}\""
        if tag_read:
            retake.append(msg + f"  (a tag was read aloud: {tag_read})")
        elif op == "replace" and i2 - i1 == j2 - j1 and all(t["prob"] < 0.7 for t in ttoks[j1:j2]):
            listen.append(msg + "  (Whisper unsure, may be fine)")
        else:
            retake.append(msg)
    t2s = {v: k for k, v in s2t.items()}

    # 2. pauses: silence times come from the audio (exact). Whisper word times can be ~0.3s off, so the
    # silences are matched to word boundaries in order (each boundary used once, punctuation preferred).
    limits = {None: 0.30, "comma": 0.70, "sentence": 1.0, "planned": 1.5, "long": 2.2}
    kinds = [stoks[t2s[j]]["after"] if j in t2s else None for j in range(len(ttoks) - 1)]
    bnd = [sorted((ttoks[j]["end"], ttoks[j + 1]["start"])) for j in range(len(ttoks) - 1)]
    inner_sil = [(s0, s1) for s0, s1 in sil if s1 > first + 0.01 and s0 < last - 0.01]
    pause_at = assign_silences(inner_sil, bnd, kinds)
    for (s0, s1), j in zip(inner_sil, [pause_at.get(i) for i in range(len(inner_sil))]):
        p = s1 - s0
        if j is None:
            listen.append(f"silence {p:.2f}s at {s0:.2f}s is not between two words (a gap inside a word?)")
            continue
        where = f"at {s0:.2f}s (between \"{ttoks[j]['w']}\" and \"{ttoks[j + 1]['w']}\")"
        if p > limits[kinds[j]]:
            if kinds[j] is None and p > 0.45:
                fix.append(f"unwanted pause {p:.2f}s in the middle of a phrase {where}: cut it to 0.10s")
            elif kinds[j] is None:
                listen.append(f"small mid-phrase pause {p:.2f}s {where}")
            else:
                fix.append(f"pause {p:.2f}s is long for a {kinds[j]} break {where}: "
                           f"trim to {limits[kinds[j]] * 0.7:.2f}s")
    measured = {}
    for i, j in pause_at.items():
        measured[j] = measured.get(j, 0.0) + inner_sil[i][1] - inner_sil[i][0]
    for si, t in enumerate(stoks):
        j = s2t.get(si)
        if j is None or si == len(stoks) - 1 or j >= len(ttoks) - 1:
            continue
        p = measured.get(j, 0.0)
        if t["after"] in ("planned", "long") and p < 0.30:
            fix.append(f"planned pause did not land after \"{t['w']}\" at {ttoks[j]['end']:.2f}s "
                       f"({p:.2f}s): add silence to about {0.6 if t['after'] == 'planned' else 1.0}s")
        elif t["after"] == "sentence" and p < 0.12:
            listen.append(f"sentences run together after \"{t['w']}\" at {ttoks[j]['end']:.2f}s ({p:.2f}s)")

    # 3. start, end, clipping, length
    if first > 0.20:
        fix.append(f"{first:.2f}s of silence before the hook: trim to 0.05s")
    if dur - last > 0.8:
        fix.append(f"{dur - last:.2f}s of silence at the end: trim")
    peak = float(np.abs(a).max())
    if peak >= 0.999:
        retake.append(f"clipping (peak {peak:.3f}). Distortion is baked in.")
    speech = last - first
    if not dmin <= speech <= dmax:
        listen.append(f"speech length {speech:.1f}s is outside {dmin:.0f}-{dmax:.0f}s")

    # 4. per line: pace and loudness against the median line
    rows = []
    for li, l in enumerate(lines):
        js = sorted(s2t[si] for si, t in enumerate(stoks) if t["line"] == li and si in s2t)
        if not js:
            retake.append(f"line {li + 1} not found in the take: \"{l['text'][:50]}\"")
            continue
        t0, t1 = ttoks[js[0]]["start"], ttoks[js[-1]]["end"]
        inner = sum(min(s1, t1) - max(s0, t0) for s0, s1 in sil if s0 < t1 and s1 > t0)
        talk = max(t1 - t0 - inner, 0.1)
        seg = db[int(t0 / hop): int(t1 / hop) + 1]
        seg = seg[seg >= thr]
        rows.append({"line": li + 1, "start": t0, "end": t1, "wpm": l["words"] / talk * 60,
                     "db": float(seg.mean()) if len(seg) else -99.0, "tags": l["tags"], "words": l["words"]})
    if rows:
        mw = float(np.median([r["wpm"] for r in rows if r["words"] >= 4] or [r["wpm"] for r in rows]))
        md = float(np.median([r["db"] for r in rows]))
        for r in rows:
            r["dwpm"], r["ddb"] = r["wpm"] / mw - 1, r["db"] - md
            slow_ok = any(t in SLOW_TAGS for t in r["tags"])
            quiet_ok = any(t in QUIET_TAGS for t in r["tags"])
            if r["words"] >= 4 and (r["dwpm"] > 0.25 or (r["dwpm"] < -0.25 and not (slow_ok and r["dwpm"] > -0.45))):
                listen.append(f"line {r['line']} at {r['start']:.1f}s is {abs(r['dwpm']) * 100:.0f}% "
                              f"{'faster' if r['dwpm'] > 0 else 'slower'} than the rest ({r['wpm']:.0f} wpm)")
            if r["ddb"] > 4 or (r["ddb"] < -4 and not (quiet_ok and r["ddb"] > -9)):
                listen.append(f"line {r['line']} at {r['start']:.1f}s is {abs(r['ddb']):.1f} dB "
                              f"{'louder' if r['ddb'] > 0 else 'quieter'} than the rest")
    for t in ttoks:
        if t["prob"] < 0.6:
            listen.append(f"unsure word \"{t['w']}\" at {t['start']:.2f}s (confidence {t['prob']:.2f})")

    out = [f"# Voice QA: {pathlib.Path(audio_path).name}", "",
           f"Speech {first:.2f}-{last:.2f}s ({speech:.1f}s of {dur:.1f}s), peak {peak:.3f}, "
           f"{len(sil)} silences of 0.2s+.", ""]
    for name, items, note in [("RETAKE (costs credits: regenerate only these lines)", retake, ""),
                              ("POST-FIX (free: done in the edit, no new take)", fix, ""),
                              ("LISTEN (check these spots by ear)", listen, "")]:
        out.append(f"## {name}: {len(items)}")
        out += [f"- {x}" for x in items] or ["- none"]
        out.append("")
    out.append("## Lines")
    out.append("| line | start | wpm | vs median | loudness vs median | tags |")
    out.append("|---|---|---|---|---|---|")
    for r in rows:
        out.append(f"| {r['line']} | {r['start']:.1f}s | {r['wpm']:.0f} | {r['dwpm'] * 100:+.0f}% | "
                   f"{r['ddb']:+.1f} dB | {' '.join(r['tags'])} |")
    out.append("")
    out.append("RESULT: " + ("RETAKE the lines above (only those lines)." if retake else
                             "No retake needed. Apply the POST-FIX list, then one full listen."))
    text = "\n".join(out)
    dest = pathlib.Path(audio_path).with_suffix(".qa.md")
    dest.write_text(text, encoding="utf-8")
    print(text)
    print(f"\nwrote {dest}")
    return 1 if retake else 0


if __name__ == "__main__":
    args = sys.argv[1:]
    if args[:1] == ["pre"] and len(args) == 2:
        sys.exit(pre(args[1]))
    if args[:1] == ["post"] and len(args) >= 4:
        opt = dict(zip(args[4::2], args[5::2]))
        sys.exit(post(args[1], args[2], args[3], float(opt.get("--min", 52)), float(opt.get("--max", 60))))
    print(__doc__)
    sys.exit(0 if args[:1] in (["--help"], ["-h"]) else 2)
