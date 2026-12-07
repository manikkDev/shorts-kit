"""venv: any (standard library only; needs node_modules in the Remotion project and ffmpeg on PATH)

Render a Remotion composition in short chunks (a fresh browser each time, so RAM stays low), render the
audio separately, then join everything with ffmpeg. Every Remotion step goes through safe_run (RAM guard,
low priority). Port of render-chunks.ps1.

    python render_chunks.py --comp MyShort --frames 3540 --out out/short.mp4 [--chunk 90] [--project remotion]
"""
from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from safe_run import guarded_run  # noqa: E402


def remotion_cli(project: Path) -> list:
    """The project's own Remotion CLI (pinned by its package-lock); npx as a fallback."""
    local = project / "node_modules" / ".bin" / ("remotion.cmd" if sys.platform == "win32" else "remotion")
    return [str(local)] if local.exists() else ["npx", "--no-install", "remotion"]


def default_project() -> str:
    return "remotion" if Path("remotion/package.json").exists() else "."


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Render a Remotion composition in RAM-safe chunks, then join with ffmpeg.")
    ap.add_argument("--comp", required=True, help="composition id")
    ap.add_argument("--frames", required=True, type=int, help="total frame count")
    ap.add_argument("--out", required=True, help="output .mp4 (relative to the project)")
    ap.add_argument("--chunk", type=int, default=90, help="frames per chunk (default 90)")
    ap.add_argument("--project", default=default_project(), help="Remotion project folder (default: ./remotion or .)")
    ap.add_argument("--crf", type=int, default=16)
    ap.add_argument("--no-audio", action="store_true")
    ap.add_argument("--wait-minutes", type=float, default=240, help="how long to wait for free RAM before each step")
    a = ap.parse_args(argv)

    project = Path(a.project).resolve()
    cli = remotion_cli(project)
    tmp = project / "out" / f"_chunks_{a.comp}"
    tmp.mkdir(parents=True, exist_ok=True)
    for f in tmp.iterdir():
        if f.is_file():
            f.unlink()

    if guarded_run([*cli, "bundle", "--out-dir=build", "--log=error"], 1.2, 0.5, 10, a.wait_minutes, cwd=project):
        print("bundle failed")
        return 1

    parts = []
    for s in range(0, a.frames, a.chunk):
        e = min(s + a.chunk - 1, a.frames - 1)
        f = tmp / f"part_{s:04d}.mp4"
        for attempt in range(1, 6):
            rc = guarded_run([*cli, "render", "build", a.comp, str(f), f"--frames={s}-{e}", "--muted", "--codec=h264",
                              f"--crf={a.crf}", "--image-format=jpeg", "--jpeg-quality=95", "--concurrency=1",
                              "--offthreadvideo-cache-size-in-bytes=150000000", "--offthreadvideo-video-threads=1",
                              "--log=error"], 1.4, 0.45, 20, a.wait_minutes, cwd=project)
            if rc == 0:
                break
            print(f"chunk {s}-{e} stopped (try {attempt}), will retry when RAM frees up", flush=True)
            time.sleep(20)
        else:
            print(f"chunk {s}-{e} failed 5 times")
            return 1
        print(f"chunk {s}-{e} done", flush=True)
        parts.append(f"file '{f.as_posix()}'")

    lst = tmp / "list.txt"
    lst.write_text("\n".join(parts) + "\n", encoding="utf-8")
    video = tmp / "video.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(video)],
                   check=True)
    out = project / a.out
    out.parent.mkdir(parents=True, exist_ok=True)
    if a.no_audio:
        shutil.copy2(video, out)
    else:
        wav = tmp / "audio.wav"
        if guarded_run([*cli, "render", "build", a.comp, str(wav), "--codec=wav", "--log=error"], 1.0, 0.45, 10,
                       a.wait_minutes, cwd=project):
            print("audio render failed")
            return 1
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(video), "-i", str(wav), "-c:v", "copy", "-c:a", "aac",
                        "-b:a", "320k", "-ar", "48000", "-shortest", str(out)], check=True)
    print(f"DONE -> {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
