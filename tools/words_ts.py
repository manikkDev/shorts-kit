"""Make a Remotion words.ts (caption words with times) from a voice script.
venv: none (stdlib)

  python tools/words_ts.py estimate <script.voice.txt> <display.json> <out words.ts> [--wpm 135]
  python tools/words_ts.py align <script.voice.txt> <display.json> <out words.ts> --words <take words.json>

- Times are ESTIMATED from the script (syllables + punctuation pauses, scaled to the measured wpm),
  so a short can be built before the voice exists. The file says ESTIMATED = true.
- display.json: [["voice phrase", "caption text"], ...] in script order, e.g. ["eleven kilometres", "11 km"].
  The voice text spells numbers out; captions show digits. One caption word then spans the whole phrase.
- align: real times from the take's word list ({"words": [[text, start, end], ...]}: the ElevenLabs alignment,
  moved by tools/voice_edit.py if the voice was edited). The words must be the script's words in order.
"""
import json
import re
import sys

PUNCT = ".,?!…:;—\"'“”‘’()"
PAUSE_TAG = {"short pause": 0.45, "pause": 0.8, "long pause": 1.2}


def syllables(word):
    core = re.sub(r"[^A-Za-z\-]", "", word)
    if core.isupper() and 1 < len(core) <= 4:  # acronym: G-P-S
        return len(core)
    n = 0
    for part in core.lower().split("-"):
        groups = re.findall(r"[aeiouy]+", part)
        k = len(groups) - (1 if part.endswith("e") and len(groups) > 1 and not part.endswith("le") else 0)
        n += max(1, k)
    return max(1, n)


def gap_after(raw):
    if "…" in raw or "..." in raw:
        return 0.55
    if raw.rstrip("\"'”’)")[-1:] in ".?!":
        return 0.42
    if raw[-1:] in ":;—":
        return 0.3
    if raw[-1:] == ",":
        return 0.22
    return 0.0


def chunks(script_text):
    """-> list of {raw, core, line, pre} (pre = pause tag time before this word)."""
    out, pending = [], 0.0
    lines = [l.strip() for l in script_text.splitlines() if l.strip()]
    for li, line in enumerate(lines):
        for m in re.finditer(r"\[([^\]]+)\]|[^\s\[\]]+", line):
            if m.group(1) is not None:
                pending += PAUSE_TAG.get(m.group(1).strip().lower(), 0.0)
                continue
            raw = m.group(0).replace("...", "…")
            core = raw.strip(PUNCT)
            if not core:  # a lone "…"
                if out:
                    out[-1]["raw"] += "…"
                continue
            out.append({"raw": raw, "core": core, "line": li, "pre": pending})
            pending = 0.0
    return out


def estimate(cs, wpm):
    n_words = len(cs)
    gaps = []
    for i, c in enumerate(cs):
        g = gap_after(c["raw"])
        if i + 1 < len(cs):
            if cs[i + 1]["line"] != c["line"] and g == 0.0:
                g = 0.4
            g += cs[i + 1]["pre"]
        else:
            g = 0.0
        gaps.append(g)
    lead = cs[0]["pre"] if cs else 0.0
    total = n_words / wpm * 60.0
    weights = [syllables(c["core"]) + 0.5 for c in cs]
    k = (total - lead - sum(gaps)) / sum(weights)
    assert k > 0.05, f"pauses use up the whole {total:.1f} s; check the script or wpm"
    t = lead
    for c, w, g in zip(cs, weights, gaps):
        c["s"], c["e"], c["pause"] = round(t, 3), round(t + w * k, 3), round(g, 3)
        t = c["e"] + g
    return cs


def align(cs, words):
    assert len(words) == len(cs), f"take has {len(words)} words, script {len(cs)}"
    for c, (w, s, e) in zip(cs, words):
        assert w.strip(PUNCT).lower() == c["core"].lower(), f"take word {w!r} != script {c['raw']!r}"
        c["s"], c["e"] = s, e
    for a, b in zip(cs, cs[1:]):
        a["e"] = min(a["e"], b["s"])  # alignment ends can overlap the next start by a step
        a["pause"] = round(b["s"] - a["e"], 3)
    cs[-1]["pause"] = 0.0
    return cs


def apply_display(cs, pairs):
    """Merge each voice phrase into one caption word (keeps the last word's trailing punctuation)."""
    pos = 0
    for phrase, shown in pairs:
        want = [w.lower() for w in phrase.split()]
        for i in range(pos, len(cs) - len(want) + 1):
            if [c["core"].lower() for c in cs[i:i + len(want)]] == want:
                last = cs[i + len(want) - 1]
                trail = last["raw"][len(last["raw"].rstrip(PUNCT)):]
                lead = cs[i]["raw"][:len(cs[i]["raw"]) - len(cs[i]["raw"].lstrip(PUNCT))]
                cs[i:i + len(want)] = [{**cs[i], "raw": lead + shown + trail, "e": last["e"], "pause": last["pause"]}]
                pos = i + 1
                break
        else:
            sys.exit(f"display phrase not found in order: {phrase!r}")
    return cs


def write_ts(cs, out_path, src, wpm, real=False):
    rows = []
    for i, c in enumerate(cs):
        prev = cs[i - 1] if i else None
        seg = prev is None or prev["line"] != c["line"] or prev["raw"].rstrip("\"'”’)")[-1:] in ".?!…"
        rows.append(f'  {{ w: {json.dumps(c["raw"], ensure_ascii=False)}, s: {c["s"]}, e: {c["e"]}, '
                    f'pause: {c["pause"]}, line: {c["line"]}, seg: {str(seg).lower()} }},')
    body = "\n".join(rows)
    text = (f"// GENERATED by tools/words_ts.py from {src}. Do not edit by hand.\n"
            + ("// REAL times from the voice take.\nexport const ESTIMATED = false;\n" if real else
               f"// ESTIMATED times ({wpm} wpm, syllables + pauses). Re-generate from the real take after the voice gate.\n"
               "export const ESTIMATED = true;\n") +
            f"export type Word = {{ w: string; s: number; e: number; pause: number; line: number; seg: boolean }};\n"
            f"export const WORDS: Word[] = [\n{body}\n];\n"
            f"export const VOICE_END = {cs[-1]['e']};\n")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def main():
    args = sys.argv[1:]
    wpm = 135.0
    if "--wpm" in args:
        i = args.index("--wpm")
        wpm = float(args[i + 1])
        del args[i:i + 2]
    words = None
    if "--words" in args:
        i = args.index("--words")
        with open(args[i + 1], encoding="utf-8") as f:
            words = json.load(f)["words"]
        del args[i:i + 2]
    if len(args) != 4 or args[0] not in ("estimate", "align") or (args[0] == "align") != (words is not None):
        sys.exit(__doc__)
    mode, script, display, out = args
    with open(script, encoding="utf-8") as f:
        cs = chunks(f.read())
    n = len(cs)
    if mode == "align":
        cs = align(cs, words)
    else:
        cs = estimate(cs, wpm)
        assert abs(cs[-1]["e"] - n / wpm * 60) < 0.01
    assert all(a["e"] <= b["s"] for a, b in zip(cs, cs[1:]))
    with open(display, encoding="utf-8") as f:
        cs = apply_display(cs, json.load(f))
    write_ts(cs, out, script.replace("\\", "/").split("/videos/")[-1], int(wpm), real=mode == "align")
    lines = {}
    for c in cs:
        lines.setdefault(c["line"], []).append(c)
    for li, ws in lines.items():
        print(f"L{li + 1:>2} {ws[0]['s']:6.2f}–{ws[-1]['e']:6.2f}  " + " ".join(f"{w['raw']}@{w['s']:.2f}" for w in ws))
    print(f"{n} spoken words, voice ends at {cs[-1]['e']:.2f} s ({mode})")


if __name__ == "__main__":
    main()
