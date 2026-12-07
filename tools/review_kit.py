"""venv: audio (numpy, Pillow; ffmpeg + ffprobe on PATH)

Critique kit made from a RENDERED video (never from code).
    python review_kit.py <video.mp4> <out_dir>
Writes: contact.jpg (2 fps, 6 across, timestamps) · phone.jpg (1 fps at 360 px wide) ·
        strip_fast1.jpg / strip_fast2.jpg (12 consecutive frames at the 2 fastest moments) · metrics.json
"""
import argparse
import json
import os
import subprocess

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ap = argparse.ArgumentParser(description="Contact sheets and motion metrics from a rendered video.")
ap.add_argument("video")
ap.add_argument("out_dir")
_a = ap.parse_args()
src, out = _a.video, _a.out_dir
os.makedirs(out, exist_ok=True)


def _font(size=15):
    for f in ("C:/Windows/Fonts/consola.ttf", "/System/Library/Fonts/Menlo.ttc", "/Library/Fonts/Menlo.ttc",
              "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"):
        try:
            return ImageFont.truetype(f, size)
        except Exception:
            pass
    return ImageFont.load_default()


FONT = _font()


def probe(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate:format=duration", "-of", "json", p], capture_output=True, text=True)
    j = json.loads(r.stdout)
    s = j["streams"][0]
    n, d = map(int, s["r_frame_rate"].split("/"))
    return s["width"], s["height"], n / d, float(j["format"]["duration"])


def frames(path, w, h, fps=None, gray=False):
    vf = (f"fps={fps}," if fps else "") + f"scale={w}:{h}:flags=area"
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", vf, "-f", "rawvideo", "-pix_fmt", "gray" if gray else "rgb24", "-"], capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.uint8)
    return a.reshape(-1, h, w) if gray else a.reshape(-1, h, w, 3)


def tile(ims, cols, labels, path, pad=6, lab=20, bg=(18, 18, 18)):
    w, h = ims[0].size
    rows = (len(ims) + cols - 1) // cols
    S = Image.new("RGB", (cols * (w + pad) + pad, rows * (h + lab + pad) + pad), bg)
    d = ImageDraw.Draw(S)
    for i, (im, l) in enumerate(zip(ims, labels)):
        x = pad + (i % cols) * (w + pad)
        y = pad + (i // cols) * (h + lab + pad)
        S.paste(im, (x, y + lab))
        d.text((x + 2, y + 2), l, fill=(235, 235, 120), font=FONT)
    S.save(path, quality=88)


W, H, FPS, DUR = probe(src)
even = lambda v: int(round(v / 2)) * 2  # noqa: E731
fit = lambda side: (even(side * W / max(W, H)), even(side * H / max(W, H)))  # noqa: E731  keep the aspect (vertical too)
M = {"source": src, "fps": round(FPS, 3), "duration": round(DUR, 3)}

# 1. contact sheet, 2 fps
fr = frames(src, *fit(384), fps=2)
tile([Image.fromarray(f) for f in fr], 6, [f"{i / 2:.1f}s" for i in range(len(fr))], f"{out}/contact.jpg")

# 2. phone test: 1 fps at 360 px wide (what a phone feed shows)
ph = frames(src, 360, even(360 * H / W), fps=1)
tile([Image.fromarray(f) for f in ph], 6, [f"{i}s" for i in range(len(ph))], f"{out}/phone.jpg")

# 3. motion energy per frame -> fastest moments, static runs, blank frames
g = frames(src, 320, 180, gray=True).astype(np.float32)
energy = np.abs(np.diff(g, axis=0)).mean(axis=(1, 2))
M["motion_mean"] = round(float(energy.mean()), 3)
static = energy < 0.15
run = best = 0
best_end = 0
for i, s in enumerate(static):
    run = run + 1 if s else 0
    if run > best:
        best, best_end = run, i
M["longest_static_run_s"] = round(best / FPS, 2)
M["longest_static_run_at_s"] = round((best_end - best) / FPS, 2)
blank = [i for i in range(len(g)) if g[i].std() < 3]
M["near_blank_frames"] = len(blank)
M["near_blank_first_s"] = [round(i / FPS, 2) for i in blank[:10]]
# visual events = energy spikes; max gap between them
ev = np.where(energy > max(1.0, np.percentile(energy, 80)))[0]
gaps = np.diff(ev) if len(ev) > 1 else np.array([len(energy)])
M["max_gap_between_visual_events_s"] = round(float(gaps.max()) / FPS, 2) if len(gaps) else None

# 4. two fastest moments (12 consecutive frames each, at least 1 s apart)
win = np.convolve(energy, np.ones(12), "valid")
order = np.argsort(win)[::-1]
peaks = []
for i in order:
    if all(abs(i - p) > FPS for p in peaks):
        peaks.append(int(i))
    if len(peaks) == 2:
        break
M["fast_moments_s"] = [round(p / FPS, 2) for p in peaks]
for k, p in enumerate(peaks):
    sw, sh = fit(320)
    sel = f"select=between(n\\,{p}\\,{p + 11}),scale={sw}:{sh}"
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-vf", sel, "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    arr = np.frombuffer(raw, np.uint8).reshape(-1, sh, sw, 3)
    tile([Image.fromarray(a) for a in arr], 6, [f"f{p + j} {(p + j) / FPS:.2f}s" for j in range(len(arr))], f"{out}/strip_fast{k + 1}.jpg")

with open(f"{out}/metrics.json", "w") as f:
    json.dump(M, f, indent=1)
print(json.dumps(M, indent=1))
