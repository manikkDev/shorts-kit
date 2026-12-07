"""venv: audio (Pillow for the sheet; the rest is standard library)

Bundle the Remotion project once, render a few still frames in ONE browser (the project's
scripts/stills-batch.mjs) through the RAM guard, then tile them into one sheet. Port of stills.ps1.

    python stills.py --comp MyShort --frames 0,60,130 --name hook [--cols 2] [--scale 0.5] [--no-bundle] [--project remotion]
Writes <project>/out/stills/<name>/f<frame>.png and sheet.jpg.
"""
from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from safe_run import guarded_run  # noqa: E402
from render_chunks import default_project, remotion_cli  # noqa: E402


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Render a few stills of a Remotion composition and tile them into a sheet.")
    ap.add_argument("--comp", required=True)
    ap.add_argument("--frames", required=True, help="comma list, e.g. 0,60,130")
    ap.add_argument("--name", required=True, help="output folder name under out/stills/")
    ap.add_argument("--cols", type=int, default=2)
    ap.add_argument("--tile-width", type=int, default=960)
    ap.add_argument("--scale", type=float, default=1.0, help="0.5 = half size, faster checks")
    ap.add_argument("--no-bundle", action="store_true", help="reuse the last bundle (build2/)")
    ap.add_argument("--project", default=default_project())
    a = ap.parse_args(argv)

    project = Path(a.project).resolve()
    frames = [int(x) for x in a.frames.split(",") if x.strip()]
    script = project / "scripts" / "stills-batch.mjs"
    if not script.exists():
        print(f"missing {script} (the kit's template/remotion has it)")
        return 1
    if not a.no_bundle:
        shutil.rmtree(project / "build2", ignore_errors=True)
        if guarded_run([*remotion_cli(project), "bundle", "--out-dir=build2", "--log=error"], 2, 0.8, 10, 30, cwd=project):
            print("BUNDLE FAILED")
            return 1
    out = project / "out" / "stills" / a.name
    out.mkdir(parents=True, exist_ok=True)
    rc = guarded_run(["node", str(script), "build2", a.comp, str(out), str(a.scale), ",".join(map(str, frames))],
                     2, 0.8, 3 + 2 * len(frames), 30, cwd=project)
    if rc:
        print("STILLS FAILED")
        return 1
    from tile import tile  # Pillow is only needed from here on
    tile(str(out / "sheet.jpg"), a.cols, a.tile_width, [str(out / f"f{f}.png") for f in frames])
    print(f"SHEET: {out / 'sheet.jpg'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
