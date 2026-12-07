"""venv: any (standard library only)

Run a heavy command without freezing the PC (port of safe-run.ps1, Windows and macOS).
1. Refuses to start if free RAM is below --min-start-gb (or waits up to --wait-minutes for it).
2. Runs the command at low priority, so the desktop and other apps stay responsive.
3. Checks free RAM every second and kills the whole job if it drops below --kill-below-gb.

    python safe_run.py [--min-start-gb 3] [--kill-below-gb 1.5] [--max-minutes 60] [--wait-minutes 0] -- <cmd> [args...]

Exit codes: the command's own code, or 2 = not started (low RAM), 3 = killed (RAM), 4 = killed (time limit).
"Free" RAM is what the OS can hand out now: Windows ullAvailPhys (Task Manager's "Available"),
macOS free + inactive + speculative + purgeable pages (vm_stat), Linux MemAvailable.
"""
from __future__ import annotations

import argparse
import os
import re
import shutil
import signal
import subprocess
import sys
import time


def free_gb() -> float:
    if os.name == "nt":
        import ctypes

        class MS(ctypes.Structure):
            _fields_ = [("dwLength", ctypes.c_ulong), ("dwMemoryLoad", ctypes.c_ulong),
                        ("ullTotalPhys", ctypes.c_ulonglong), ("ullAvailPhys", ctypes.c_ulonglong),
                        ("ullTotalPageFile", ctypes.c_ulonglong), ("ullAvailPageFile", ctypes.c_ulonglong),
                        ("ullTotalVirtual", ctypes.c_ulonglong), ("ullAvailVirtual", ctypes.c_ulonglong),
                        ("ullAvailExtendedVirtual", ctypes.c_ulonglong)]
        m = MS()
        m.dwLength = ctypes.sizeof(MS)
        ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m))
        return m.ullAvailPhys / 2**30
    if sys.platform == "darwin":
        txt = subprocess.run(["vm_stat"], capture_output=True, text=True).stdout
        page = int(re.search(r"page size of (\d+)", txt).group(1)) if "page size of" in txt else \
            int(subprocess.run(["sysctl", "-n", "hw.pagesize"], capture_output=True, text=True).stdout)
        pages = sum(int(n) for k, n in re.findall(r"Pages (free|inactive|speculative|purgeable):\s+(\d+)", txt))
        return pages * page / 2**30
    with open("/proc/meminfo") as f:
        return int(re.search(r"MemAvailable:\s+(\d+)", f.read()).group(1)) / 2**20


def kill_tree(p: subprocess.Popen) -> None:
    if os.name == "nt":
        subprocess.run(["taskkill", "/PID", str(p.pid), "/T", "/F"], capture_output=True)
    else:
        try:
            os.killpg(p.pid, signal.SIGKILL)
        except (ProcessLookupError, PermissionError):
            p.kill()


def guarded_run(cmd: list, min_start_gb: float = 3, kill_below_gb: float = 1.5, max_minutes: float = 60,
                wait_minutes: float = 0, cwd=None) -> int:
    free = free_gb()
    if free < min_start_gb and wait_minutes > 0:
        print(f"WAITING: {free:.1f} GB RAM free, need {min_start_gb} GB. Checking every 10 s (max {wait_minutes} min)...",
              flush=True)
        until = time.time() + wait_minutes * 60
        while free < min_start_gb and time.time() < until:
            time.sleep(10)
            free = free_gb()
    if free < min_start_gb:
        print(f"NOT STARTED: only {free:.1f} GB RAM free (need {min_start_gb} GB). Close big apps "
              "(Premiere, Roblox Studio, games, browsers) and try again.", flush=True)
        return 2
    exe = shutil.which(cmd[0]) or cmd[0]  # finds npx.cmd / remotion.cmd on Windows
    if os.name == "nt":
        p = subprocess.Popen([exe, *cmd[1:]], cwd=cwd, creationflags=0x00004000)  # BELOW_NORMAL_PRIORITY_CLASS
    else:
        p = subprocess.Popen([exe, *cmd[1:]], cwd=cwd, start_new_session=True, preexec_fn=lambda: os.nice(10))
    deadline = time.time() + max_minutes * 60
    lowest = free
    while p.poll() is None:
        time.sleep(1)
        free = free_gb()
        lowest = min(lowest, free)
        if free < kill_below_gb:
            print(f"STOPPED: free RAM fell to {free:.1f} GB. Killed the job to protect the PC.", flush=True)
            kill_tree(p)
            return 3
        if time.time() > deadline:
            print(f"STOPPED: took longer than {max_minutes} minutes.", flush=True)
            kill_tree(p)
            return 4
    print(f"DONE: exit code {p.returncode}. Lowest free RAM during run: {lowest:.1f} GB", flush=True)
    return p.returncode


def main(argv=None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    if "--" not in argv:
        argv = argv if any(a in ("-h", "--help") for a in argv) else ["--help"]
        cmd = []
    else:
        i = argv.index("--")
        argv, cmd = argv[:i], argv[i + 1:]
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[2], usage="%(prog)s [options] -- <cmd> [args...]")
    ap.add_argument("--min-start-gb", type=float, default=3)
    ap.add_argument("--kill-below-gb", type=float, default=1.5)
    ap.add_argument("--max-minutes", type=float, default=60)
    ap.add_argument("--wait-minutes", type=float, default=0, help=">0: wait for free RAM instead of giving up")
    a = ap.parse_args(argv)
    if not cmd:
        ap.error("no command after --")
    return guarded_run(cmd, a.min_start_gb, a.kill_below_gb, a.max_minutes, a.wait_minutes)


if __name__ == "__main__":
    sys.exit(main())
