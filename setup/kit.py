#!/usr/bin/env python3
"""Shorts Kit setup: install, link, check and sync this kit on macOS or Windows.

    python3 setup/kit.py install [--yes] [--dry-run] [--only a,b] [--skip a,b] [--replace] [--with-optional]
    python3 setup/kit.py doctor [--ci]          read-only check (secrets: set/unset only)
    python3 setup/kit.py status                 kit version, local edits, links
    python3 setup/kit.py sync                   pull the kit, relink, refresh, quick doctor
    python3 setup/kit.py link [--replace] | unlink
    python3 setup/kit.py local-md [--force]     write each skill's LOCAL.md for this machine
    python3 setup/kit.py secrets [status|check] [NAME]   check = validate the key online
    python3 setup/kit.py new-channel "<Name>" [--slug s]  a channel folder in SHORTS_HOME from the template
    python3 setup/kit.py fonts                  install the kit's fonts for this user

Install steps, in order: tools claude venvs models remotion fonts premiere link local-md claude-md
settings plugins mcp env (then a doctor run and the manual steps). Every step is idempotent: it checks
first and only acts on what is missing, so a rerun is always safe. --dry-run changes nothing;
--as-platform darwin (with --dry-run) shows the Mac plan from a Windows machine.

Standard library only and Python 3.9+, because it runs before anything else is installed.
It never prints, logs or passes a secret on a command line.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import platform
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
SETUP = KIT / "setup"
M = json.loads((SETUP / "manifest.json").read_text(encoding="utf-8"))
HOME = Path.home()
CLAUDE = Path(os.environ.get("CLAUDE_CONFIG_DIR") or HOME / ".claude")
CLAUDE_JSON = (Path(os.environ["CLAUDE_CONFIG_DIR"]) if os.environ.get("CLAUDE_CONFIG_DIR") else HOME) / ".claude.json"
STAMP = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
BLOCK_BEGIN = "<!-- >>> shorts-kit: managed by setup/kit.py; edit claude/CLAUDE.global.md in the kit >>> -->"
BLOCK_END = "<!-- <<< shorts-kit <<< -->"
SH_BEGIN = "# >>> shorts-kit (managed by setup/kit.py; rerun it to change) >>>"
SH_END = "# <<< shorts-kit <<<"
CARRY = ["LOCAL.md"]  # machine-local files inside a skill folder: never in git, kept when a real folder is linked
IGNORE_DIFF = {"__pycache__", "LOCAL.md"}
OLD_PROJECT_SKILLS = Path("D:/Adobe Pr Exports/Ai Edits/.claude/skills")  # the PC's pre-kit project copies (info only)


class KitError(Exception):
    pass


REAL_PLAT = "windows" if os.name == "nt" else ("darwin" if sys.platform == "darwin" else "linux")
os.environ.setdefault("PYTHONUTF8", "1")
os.environ.setdefault("PYTHONIOENCODING", "utf-8")


class Opt:
    dry = False
    yes = False
    ci = False
    replace = False
    optional = False
    plat = REAL_PLAT


def win() -> bool:
    return Opt.plat == "windows"


def mac() -> bool:
    return Opt.plat == "darwin"


# ----------------------------------------------------------------------------- output


def say(s: str = "") -> None:
    print(s, flush=True)


def section(t: str) -> None:
    say(f"\n== {t} ==")


def ok(s: str) -> None:
    say(f"  ok    {s}")


def act(s: str) -> None:
    say(f"  ->    {s}")


def info(s: str) -> None:
    say(f"  info  {s}")


def warn(s: str) -> None:
    say(f"  WARN  {s}")


def bad(s: str) -> None:
    say(f"  FAIL  {s}")


def ask(question: str) -> bool:
    if Opt.yes or Opt.dry:
        return True
    if not sys.stdin.isatty():
        warn(f"not asked (no terminal, no --yes): {question}")
        return False
    try:
        return input(f"  ?     {question} [y/N] ").strip().lower() in ("y", "yes")
    except EOFError:  # piped / agent shell: treat as "no"
        warn(f"not asked (no input, no --yes): {question}")
        return False


# ----------------------------------------------------------------------------- processes


def _shown(cmd: list) -> str:
    return " ".join(c if re.fullmatch(r"[\w@%+=:,./\\-]+", c) else json.dumps(c) for c in cmd)


def run(cmd, check=True, capture=False, cwd=None, probe=False, timeout=None):
    """Run a command. probe=True marks a read-only command that also runs in --dry-run."""
    cmd = [str(c) for c in cmd]
    if Opt.dry and not probe:
        act(f"(dry run) {_shown(cmd)}" + (f"   [in {cwd}]" if cwd else ""))
        return subprocess.CompletedProcess(cmd, 0, "", "")
    env = None
    if os.name == "nt" and Path(cmd[0]).name.lower() in ("powershell", "powershell.exe"):
        # Windows PowerShell 5.1 started from PowerShell 7 inherits pwsh's PSModulePath and cannot load its built-ins.
        env = {k: v for k, v in os.environ.items() if k.upper() != "PSMODULEPATH"}
    try:
        r = subprocess.run(cmd, cwd=cwd, text=True, encoding="utf-8", errors="replace",
                           capture_output=capture, timeout=timeout, env=env)
    except (FileNotFoundError, PermissionError, OSError, subprocess.TimeoutExpired) as e:
        if check:
            raise KitError(f"could not run {_shown(cmd)}: {e}")
        return subprocess.CompletedProcess(cmd, 127, "", str(e))
    if check and r.returncode != 0:
        tail = ((r.stderr or "") + (r.stdout or ""))[-1500:] if capture else ""
        raise KitError(f"failed ({r.returncode}): {_shown(cmd)}\n{tail}".rstrip())
    return r


def out(cmd, timeout=60, cwd=None) -> str:
    """A read-only probe: stripped stdout, or '' on any failure."""
    if any(c is None for c in cmd):
        return ""
    r = run(cmd, check=False, capture=True, probe=True, timeout=timeout, cwd=cwd)
    return (r.stdout or "").strip() if r.returncode == 0 else ""


def version_of(text: str):
    m = re.search(r"(\d+)\.(\d+)(?:\.(\d+))?", text or "")
    return tuple(int(x or 0) for x in m.groups()) if m else None


def vstr(v) -> str:
    return ".".join(map(str, v)) if v else "not found"


def add_path(*dirs) -> None:
    """Put directories on this process's PATH so later steps find what earlier steps installed."""
    parts = os.environ.get("PATH", "").split(os.pathsep)
    for d in reversed([str(d) for d in dirs if d and Path(d).is_dir()]):
        if d not in parts:
            parts.insert(0, d)
    os.environ["PATH"] = os.pathsep.join(parts)


def search_dirs() -> list:
    d = [HOME / ".local" / "bin"]
    if mac():
        d += [Path("/opt/homebrew/bin"), Path("/usr/local/bin"),
              Path("/opt/homebrew/opt/node@22/bin"), Path("/usr/local/opt/node@22/bin")]
    if win():
        la = Path(os.environ.get("LOCALAPPDATA", HOME / "AppData" / "Local"))
        pf = Path(os.environ.get("ProgramFiles", "C:/Program Files"))
        d += [la / "Microsoft" / "WinGet" / "Links", pf / "nodejs", pf / "GitHub CLI", pf / "Git" / "cmd"]
    return d


def which(name: str):
    if Opt.plat != REAL_PLAT:  # simulating another OS: this machine's tools do not count
        return None
    hit = shutil.which(name)
    if hit:
        return hit
    for d in search_dirs():
        for cand in (d / name, d / f"{name}.exe", d / f"{name}.cmd"):
            if cand.is_file():
                return str(cand)
    return None


def tool(name: str):
    """which(), but a simulated --as-platform dry run gets the bare name so it can print the plan."""
    return which(name) or (name if Opt.dry and Opt.plat != REAL_PLAT else None)


def mac_arm() -> bool:
    return platform.machine().lower() in ("arm64", "aarch64") or (mac() and REAL_PLAT != "darwin")


# ----------------------------------------------------------------------------- Windows env


def win_user_env(name: str):
    if os.name != "nt":
        return None
    import winreg
    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as k:
            return winreg.QueryValueEx(k, name)[0]
    except OSError:
        return None


def win_set_user_env(name: str, value: str) -> None:
    import winreg
    with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment", 0, winreg.KEY_SET_VALUE) as k:
        winreg.SetValueEx(k, name, 0, winreg.REG_SZ, value)


def win_broadcast_env() -> None:
    import ctypes
    from ctypes import wintypes
    res = wintypes.DWORD()
    ctypes.windll.user32.SendMessageTimeoutW(0xFFFF, 0x001A, 0, "Environment", 0x0002, 5000, ctypes.byref(res))


# ----------------------------------------------------------------------------- paths


def env_or(name: str, default: Path) -> Path:
    v = os.environ.get(name) or win_user_env(name) or (_profile_value(name) if REAL_PLAT != "windows" else "")
    return Path(v).expanduser() if v else default


class Paths:
    def __init__(self) -> None:
        self.home = env_or("SHORTS_HOME", KIT.parent)
        self.ai = env_or("SHORTS_AI_HOME", self.home / "_shorts-ai")
        self.venvs = self.ai / "venvs"
        self.models = self.ai / "models"
        self.tools = KIT / "tools"
        self.skills_src = KIT / "claude" / "skills"
        self.agents_src = KIT / "claude" / "agents"
        self.remotion = KIT / M["remotion"]["template"]

    def fmt(self, s: str) -> str:
        return s.replace("{AI}", str(self.ai)).replace("{KIT}", KIT.as_posix())


P = Paths()


def venv_python(name: str) -> Path:
    v = P.venvs / name
    return v / "Scripts" / "python.exe" if win() else v / "bin" / "python"


def has_nvidia() -> bool:
    return win() and bool(which("nvidia-smi"))


def kit_skills() -> list:
    return sorted(p for p in P.skills_src.iterdir() if p.is_dir() and (p / "SKILL.md").exists())


def channels() -> list:
    """Channel folders in SHORTS_HOME: any subfolder with a CHANNEL.md (the kit itself never counts)."""
    if not P.home.is_dir():
        return []
    return sorted(d for d in P.home.iterdir() if d.is_dir() and (d / "CHANNEL.md").exists() and d != KIT)


# ----------------------------------------------------------------------------- text blocks, downloads


def replace_block(old: str, begin: str, end: str, block: str) -> str:
    pat = re.compile(re.escape(begin) + r".*?" + re.escape(end), re.S)
    if pat.search(old):
        return pat.sub(lambda _m: block, old, count=1)
    return (old.rstrip() + "\n\n" if old.strip() else "") + block + "\n"


def write_text(path: Path, text: str) -> None:
    if Opt.dry:
        act(f"(dry run) write {path}")
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def http(url: str, timeout: int = 60, headers=None, data=None, method=None):
    h = {"User-Agent": "shorts-kit-setup", **(headers or {})}
    req = urllib.request.Request(url, headers=h, data=data, method=method)
    return urllib.request.urlopen(req, timeout=timeout)


def download(url: str, dest: Path) -> None:
    act(f"download {url}")
    with http(url, timeout=120) as r, open(dest, "wb") as f:
        total = int(r.headers.get("Content-Length") or 0)
        done, shown = 0, -10
        while True:
            chunk = r.read(1 << 20)
            if not chunk:
                break
            f.write(chunk)
            done += len(chunk)
            if total and done * 100 // total >= shown + 10:
                shown = done * 100 // total
                say(f"        {shown}% of {total >> 20} MB")


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


# ============================================================================= steps


def step_tools() -> None:
    section("tools (git, gh, python, node, uv, ffmpeg)")
    if mac():
        brew = tool("brew")
        if not brew:
            raise KitError("Homebrew is missing. Run setup/install.sh, which installs it (see setup/MAC.md).")
        missing = [f for f in M["brew"]
                   if run([brew, "list", "--versions", f], check=False, capture=True, probe=True).returncode != 0]
        if not missing:
            ok("Homebrew: " + ", ".join(M["brew"]))
        elif ask(f"Install with Homebrew: {', '.join(missing)}?"):
            run([brew, "install", *missing])
        else:
            warn("skipped: " + ", ".join(missing))
        prefix = Path(out([brew, "--prefix"]) or ("/opt/homebrew" if mac_arm() else "/usr/local"))
        add_path(prefix / "bin", prefix / "opt" / "node@22" / "bin")
    elif win():
        winget = which("winget")
        for key, wid in M["winget"].items():
            hit = which(key)
            if hit:
                ok(f"{key}: {hit}")
                continue
            if not winget:
                bad(f"{key} is missing and winget is not available: install {wid} by hand")
                continue
            if ask(f"Install {key} with winget ({wid})?"):
                run([winget, "install", "-e", "--id", wid, "--silent",
                     "--accept-source-agreements", "--accept-package-agreements"])
            else:
                warn(f"skipped {key}")
        la = Path(os.environ.get("LOCALAPPDATA", HOME / "AppData" / "Local"))
        add_path(la / "Microsoft" / "WinGet" / "Links")
        git = which("git")
        if git and out([git, "config", "--global", "core.longpaths"]) != "true":
            act("git config --global core.longpaths true (node_modules paths get deep)")
            run([git, "config", "--global", "core.longpaths", "true"])
    else:
        warn("Linux: install git, gh, python 3.11+, node 22, uv and ffmpeg with your package manager")
    node = which("node")
    v = version_of(out([node, "--version"])) if node else None
    if not v:
        warn("node not found yet (open a new terminal if it was just installed)")
    elif v[0] < M["node_min_major"]:
        warn(f"node {vstr(v)} is older than {M['node_min_major']} (Remotion needs {M['node_engines']})")
    else:
        ok(f"node {vstr(v)}")
    for t in ("ffmpeg", "ffprobe"):
        if not which(t):
            warn(f"{t} not on PATH yet (open a new terminal if it was just installed)")


def claude_exe():
    return which("claude")


def step_claude() -> None:
    section("Claude Code CLI")
    c = claude_exe()
    if c:
        ok(f"{c} ({out([c, '--version']) or 'version unknown'})")
        return
    if not ask("Install the Claude Code CLI (Anthropic's native installer)?"):
        warn("skipped: the plugins and mcp steps need it")
        return
    if win():
        run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-Command", M["claude_install"]["windows"]])
    else:
        run(["bash", "-c", M["claude_install"]["posix"]])
    add_path(HOME / ".local" / "bin")


# ----------------------------------------------------------------------------- venvs


def req_file(name: str) -> Path:
    r = M["venvs"][name]["requirements"]
    return SETUP / "requirements" / (r["nvidia"] if "nvidia" in r and has_nvidia() else r["default"])


def pins_of(req: Path) -> dict:
    pins = {}
    for line in req.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\s*([A-Za-z0-9_.-]+)==([^\s;#]+)", line)
        if m:
            pins[m.group(1)] = m.group(2)
    return pins


def missing_packages(py, req: Path) -> list:
    pins = pins_of(req)
    if not py or not Path(py).exists():
        return list(pins)
    code = ("import importlib.metadata as m, json, sys\n"
            "r = json.loads(sys.argv[1]); bad = []\n"
            "for n, v in r.items():\n"
            "    try:\n"
            "        if m.version(n) != v: bad.append(n)\n"
            "    except m.PackageNotFoundError: bad.append(n)\n"
            "print(json.dumps(bad))")
    raw = out([py, "-c", code, json.dumps(pins)], timeout=120)
    try:
        return json.loads(raw)
    except ValueError:
        return list(pins)


def step_venvs() -> None:
    section(f"Python venvs in {P.venvs} (uv, Python {M['python']['venv_version']})")
    uv = tool("uv")
    for name, v in M["venvs"].items():
        py = venv_python(name)
        if not v["required"] and not Opt.optional and not py.exists():
            info(f"{name}: optional, not installed ({v['used_by']}; install with --with-optional)")
            continue
        req = req_file(name)
        miss = missing_packages(py, req)
        if py.exists() and not miss:
            ok(f"{name}: {len(pins_of(req))} packages at the pinned versions ({req.name})")
            continue
        if not uv:
            bad(f"{name}: uv not found (install step 'tools', then open a new terminal)")
            continue
        if not ask(f"{'Create' if not py.exists() else 'Update'} venv '{name}' from {req.name} "
                   f"({len(miss)} package(s) to install)?"):
            warn(f"skipped {name}")
            continue
        if not py.exists():
            run([uv, "venv", "--python", M["python"]["venv_version"], P.venvs / name])
        extra = v.get("uv_args_nvidia", []) if req.name.endswith("cuda.txt") else []
        run([uv, "pip", "install", "--python", py, "-r", req, *extra])
    if not has_nvidia():
        info("no NVIDIA GPU here: the whisper venv is the CPU build (int8); transcribe.py --device auto picks it")


def step_models() -> None:
    section(f"models in {P.models} (optional, large downloads)")
    k = M["models"]["kokoro"]
    dest = Path(P.fmt(k["dest"]))
    have = [n for n, f in k["files"].items() if (dest / n).exists() and (dest / n).stat().st_size == f["bytes"]]
    want_tts = Opt.optional or venv_python("tts").exists()
    if len(have) == len(k["files"]):
        ok(f"kokoro: {', '.join(have)}")
    elif not want_tts:
        info("kokoro: not downloaded (only the optional tts venv uses it; --with-optional)")
    elif ask(f"Download the Kokoro model files (about {sum(f['bytes'] for f in k['files'].values()) >> 20} MB, SHA-256 checked)?"):
        for n, f in k["files"].items():
            if n in have:
                continue
            if Opt.dry:
                act(f"(dry run) download {f['url']} -> {dest / n} and check sha256")
                continue
            dest.mkdir(parents=True, exist_ok=True)
            tmp = dest / (n + ".part")
            download(f["url"], tmp)
            if sha256(tmp) != f["sha256"]:
                tmp.unlink()
                raise KitError(f"{n}: SHA-256 differs from setup/manifest.json (download corrupted or changed upstream)")
            tmp.replace(dest / n)
            ok(f"{n} (SHA-256 verified)")
    w = M["models"]["whisper"]
    py = venv_python("whisper")
    if not Opt.optional:
        info(f"whisper {w['name']}: downloads on first transcription ({w['size']}); --with-optional pre-pulls it")
    elif not py.exists() and not Opt.dry:
        warn("whisper venv missing: run the venvs step first")
    elif ask(f"Pre-pull faster-whisper {w['name']} ({w['size']}) into the Hugging Face cache?"):
        run([py, "-c", f"from faster_whisper import download_model; print(download_model({w['name']!r}))"])


def remotion_installed(project: Path):
    f = project / "node_modules" / "remotion" / "package.json"
    try:
        return json.loads(f.read_text(encoding="utf-8")).get("version")
    except (OSError, ValueError):
        return None


def step_remotion() -> None:
    section(f"Remotion {M['remotion']['version']} template ({P.remotion})")
    if not (P.remotion / "package.json").exists():
        warn(f"{P.remotion / 'package.json'} missing: the kit's Remotion template is not in place yet")
        return
    npm, npx = tool("npm"), tool("npx")
    if not (npm and npx):
        bad("npm/npx not found (install step 'tools', then open a new terminal)")
        return
    have = remotion_installed(P.remotion)
    if have == M["remotion"]["version"]:
        ok(f"node_modules: remotion {have}")
    elif ask(f"npm ci in the template (remotion {have or 'not installed'} -> {M['remotion']['version']}; "
             "about 1 GB, warms the npm cache for channels)?"):
        run([npm, "ci", "--no-audit", "--no-fund"], cwd=P.remotion)
    else:
        warn("skipped npm ci")
        return
    run([npx, "remotion", "browser", "ensure"], cwd=P.remotion)


# ----------------------------------------------------------------------------- fonts


def font_dir() -> Path:
    if mac():
        return HOME / "Library" / "Fonts"
    return Path(os.environ.get("LOCALAPPDATA", HOME / "AppData" / "Local")) / "Microsoft" / "Windows" / "Fonts"


def kit_fonts() -> list:
    src = KIT / M["fonts"]["dir"]
    return [(f, src / f["file"]) for f in M["fonts"]["list"] if f.get("file") and (src / f["file"]).exists()]


def step_fonts() -> None:
    section(f"fonts for this user ({font_dir()})")
    if Opt.plat == "linux":
        warn("Linux: copy assets/fonts/*.ttf to ~/.local/share/fonts by hand")
        return
    dst = font_dir()
    for f, src in kit_fonts():
        target = dst / src.name
        if target.exists() and target.stat().st_size == src.stat().st_size:
            ok(f"{f['family']}")
        else:
            act(f"install {f['family']} -> {target}")
            if not Opt.dry:
                dst.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src, target)
        if win() and os.name == "nt":
            import winreg
            key = r"Software\Microsoft\Windows NT\CurrentVersion\Fonts"
            val = f"{f['family']} (TrueType)"
            try:
                with winreg.OpenKey(winreg.HKEY_CURRENT_USER, key) as k:
                    cur = winreg.QueryValueEx(k, val)[0]
            except OSError:
                cur = None
            if cur != str(target) and not Opt.dry:
                with winreg.CreateKey(winreg.HKEY_CURRENT_USER, key) as k:
                    winreg.SetValueEx(k, val, 0, winreg.REG_SZ, str(target))
    pending = [f["family"] for f in M["fonts"]["list"] if not f.get("file")]
    if pending:
        info(f"not vendored yet (OFL, manifest 'pending'): {', '.join(pending)}; Remotion loads them itself")


# ----------------------------------------------------------------------------- Premiere


def premiere_installs() -> list:
    if mac():
        return sorted(Path("/Applications").glob("Adobe Premiere Pro*/Adobe Premiere Pro*.app")) if REAL_PLAT == "darwin" else []
    if win() and os.name == "nt":
        pf = Path(os.environ.get("ProgramFiles", "C:/Program Files")) / "Adobe"
        return sorted(pf.glob("Adobe Premiere Pro*/Adobe Premiere Pro.exe"))
    return []


def bridge_dir() -> Path:
    if mac():
        return HOME / "Library" / "Application Support" / "Adobe" / "CEP" / "extensions" / M["premiere"]["bridge_folder"]
    return Path(os.environ.get("APPDATA", HOME / "AppData" / "Roaming")) / "Adobe" / "CEP" / "extensions" / M["premiere"]["bridge_folder"]


def bridge_version():
    f = bridge_dir() / "CSXS" / "manifest.xml"
    try:
        m = re.search(r'ExtensionBundleVersion="([^"]+)"', f.read_text(encoding="utf-8", errors="replace"))
        return m.group(1) if m else None
    except OSError:
        return None


def csxs_versions() -> list:
    """CSXS versions to unlock: the manifest's plus any already present (Windows registry)."""
    vs = {f"CSXS.{n}" for n in M["premiere"]["csxs_versions"]}
    if win() and os.name == "nt":
        import winreg
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Adobe") as k:
                i = 0
                while True:
                    try:
                        n = winreg.EnumKey(k, i)
                    except OSError:
                        break
                    if n.startswith("CSXS."):
                        vs.add(n)
                    i += 1
        except OSError:
            pass
    return sorted(vs, key=lambda s: version_of(s + ".0") or (0,))


def debug_mode_missing() -> list:
    miss = []
    for v in csxs_versions():
        if win() and os.name == "nt":
            import winreg
            try:
                with winreg.OpenKey(winreg.HKEY_CURRENT_USER, rf"Software\Adobe\{v}") as k:
                    if str(winreg.QueryValueEx(k, "PlayerDebugMode")[0]) == "1":
                        continue
            except OSError:
                pass
            miss.append(v)
        elif mac():
            if out(["defaults", "read", f"com.adobe.{v}", "PlayerDebugMode"]) != "1":
                miss.append(v)
    return miss


def step_premiere() -> None:
    pin = M["premiere"]["version"]
    section(f"Premiere Pro MCP bridge (premiere-pro-mcp {pin}; only if Premiere is installed)")
    found = premiere_installs()
    if not found:
        info("Premiere Pro not found: skipped. After installing it with Creative Cloud: kit.py install --only premiere,mcp")
        return
    ok("Premiere: " + ", ".join(p.parent.name for p in found))
    npx = which("npx")
    have = bridge_version()
    if have == pin:
        ok(f"CEP bridge {have} = server pin ({bridge_dir()})")
    elif not npx:
        bad("npx not found (install step 'tools')")
        return
    elif ask(f"Install the Premiere CEP bridge {pin} (now: {have or 'none'})? Close Premiere first."):
        run([npx, "-y", f"{M['premiere']['package']}@{pin}", "--install-cep"])
    for v in debug_mode_missing():
        act(f"PlayerDebugMode = 1 for {v} (unsigned CEP panels may load)")
        if Opt.dry:
            continue
        if win():
            import winreg
            with winreg.CreateKey(winreg.HKEY_CURRENT_USER, rf"Software\Adobe\{v}") as k:
                winreg.SetValueEx(k, "PlayerDebugMode", 0, winreg.REG_SZ, "1")
        else:
            run(["defaults", "write", f"com.adobe.{v}", "PlayerDebugMode", "1"])
    if npx:
        run([npx, "-y", f"{M['premiere']['package']}@{pin}", "--doctor"], check=False)


# ----------------------------------------------------------------------------- linking


def is_junction(p: Path) -> bool:
    if os.name != "nt":
        return False
    if hasattr(os.path, "isjunction"):
        return os.path.isjunction(p)
    try:
        return bool(os.readlink(p)) and not os.path.islink(p)
    except (OSError, ValueError):
        return False


def is_link(p: Path) -> bool:
    return os.path.islink(p) or is_junction(p)


def _norm(p) -> str:
    return os.path.normcase(os.path.realpath(p))


def points_to(dst: Path, src: Path) -> bool:
    return is_link(dst) and _norm(dst) == _norm(src)


def make_link(src: Path, dst: Path) -> None:
    if Opt.dry:
        act(f"(dry run) link {dst} -> {src}")
        return
    dst.parent.mkdir(parents=True, exist_ok=True)
    if os.name == "nt":
        try:
            import _winapi
            _winapi.CreateJunction(str(src), str(dst))
        except (ImportError, AttributeError, OSError):
            run(["cmd", "/c", "mklink", "/J", str(dst), str(src)], capture=True)
    else:
        os.symlink(src, dst, target_is_directory=True)
    act(f"linked {dst} -> {src}")


def remove_link(dst: Path) -> None:
    if Opt.dry:
        act(f"(dry run) remove link {dst}")
        return
    if os.name == "nt":
        os.rmdir(dst)  # removes a junction or directory symlink, never its target's contents
    else:
        os.unlink(dst)


def _read_norm(p: Path) -> bytes:
    return p.read_bytes().replace(b"\r\n", b"\n")


def tree_diff(live: Path, kit: Path) -> list:
    """Files that differ between a real folder and the kit's copy (line endings ignored)."""
    def files(root: Path) -> set:
        res = set()
        for p in root.rglob("*"):
            rel = p.relative_to(root)
            if p.is_file() and not (set(rel.parts) & IGNORE_DIFF) and p.suffix != ".pyc":
                res.add(rel.as_posix())
        return res
    a, b = files(live), files(kit)
    diff = sorted(a ^ b)
    diff += sorted(r for r in a & b if _read_norm(live / r) != _read_norm(kit / r))
    return diff


def carry_over(live: Path, kit: Path) -> None:
    for rel in CARRY:
        s, d = live / rel, kit / rel
        if s.exists() and not d.exists():
            act(f"carry {rel} into the kit's copy")
            if not Opt.dry:
                d.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(s, d)


def backup_dir(p: Path) -> Path:
    try:
        rel = p.relative_to(CLAUDE)
    except ValueError:
        rel = Path(p.parent.name) / p.name
    dest = CLAUDE / "kit-backups" / f"shorts-kit-{STAMP}" / rel
    act(f"back up {p} -> {dest}")
    if not Opt.dry:
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(p), str(dest))
    return dest


def link_one(src: Path, dst: Path) -> int:
    if points_to(dst, src):
        ok(f"{dst.name} -> kit")
        return 0
    if is_link(dst):
        act(f"relink {dst} (pointed at {os.path.realpath(dst)})")
        remove_link(dst)
    elif dst.exists():
        diffs = tree_diff(dst, src) if dst.is_dir() else ["<not a folder>"]
        if diffs and not Opt.replace:
            warn(f"{dst} is a real folder that differs from the kit in {len(diffs)} file(s), e.g. "
                 f"{', '.join(diffs[:4])}. Not linked. Copy wanted edits into the kit, then rerun with "
                 f"--replace (the folder is backed up; LOCAL.md is carried over).")
            return 1
        carry_over(dst, src)
        backup_dir(dst)
    make_link(src, dst)
    return 0


def link_pairs() -> list:
    """(kit folder, link) pairs: every skill into ~/.claude/skills, and the agents folder into each channel's
    .claude/agents (never ~/.claude/agents: on a machine with the Roblox kit that is a link into another repo)."""
    pairs = [(s, CLAUDE / "skills" / s.name) for s in kit_skills()]
    if P.agents_src.is_dir():
        pairs += [(P.agents_src, ch / ".claude" / "agents") for ch in channels()]
    return pairs


def step_link() -> int:
    section("link the kit's skills into ~/.claude/skills (and agents into each channel)")
    problems = sum(link_one(src, dst) for src, dst in link_pairs())
    if problems:
        warn(f"{problems} folder(s) not linked (see above)")
    if REAL_PLAT == "windows" and OLD_PROJECT_SKILLS.is_dir():
        info(f"old project copies in {OLD_PROJECT_SKILLS} are left alone; work in channel folders under SHORTS_HOME")
    return problems


def cmd_unlink() -> None:
    """Swap each link for a real COPY of the kit's folder, so every skill keeps working without the kit."""
    section("unlink (links become plain copies)")
    for src, dst in link_pairs():
        if points_to(dst, src):
            remove_link(dst)
            if not Opt.dry:
                shutil.copytree(src, dst, ignore=shutil.ignore_patterns("__pycache__"))
            act(f"{dst} is now a copy (edits there no longer reach the kit)")
    say(f"  Backups of folders replaced when linking are in {CLAUDE / 'kit-backups'}")


# ----------------------------------------------------------------------------- LOCAL.md, CLAUDE.md, settings


def local_values() -> dict:
    sep = "\\" if win() else "/"
    return {
        "{{DATE}}": dt.date.today().isoformat(),
        "{{OS}}": {"windows": "Windows", "darwin": "macOS", "linux": "Linux"}[Opt.plat],
        "{{KIT}}": str(KIT),
        "{{SHORTS_HOME}}": str(P.home),
        "{{AI}}": str(P.ai),
        "{{TOOLS}}": str(P.tools),
        "{{PY_WHISPER}}": str(venv_python("whisper")),
        "{{PY_AUDIO}}": str(venv_python("audio")),
        "{{PY_TTS}}": str(venv_python("tts")) + ("" if venv_python("tts").exists() else "  (not installed: optional)"),
        "{{KOKORO}}": str(Path(P.fmt(M["models"]["kokoro"]["dest"]))),
        "{{WHISPER_DEVICE}}": "cuda (NVIDIA GPU)" if has_nvidia() else "cpu int8",
        "{{PYTHON}}": "python" if win() else "python3",
        "{{FFMPEG}}": which("ffmpeg") or "ffmpeg (not found on PATH yet)",
        "{{NODE}}": which("node") or "node (not found on PATH yet)",
        "{{PREMIERE_PIN}}": M["premiere"]["version"],
        "{{SEP}}": sep,
    }


def step_local_md(force: bool = False) -> None:
    section("LOCAL.md for each skill (machine paths; never committed)")
    vals = local_values()
    for tmpl in sorted((SETUP / "local").glob("*.LOCAL.md.tmpl")):
        skill = tmpl.name[: -len(".LOCAL.md.tmpl")]
        if not (P.skills_src / skill).is_dir():
            continue
        text = tmpl.read_text(encoding="utf-8")
        for k, v in vals.items():
            text = text.replace(k, v)
        dest = P.skills_src / skill / "LOCAL.md"
        if dest.exists():
            if dest.read_text(encoding="utf-8") == text:
                ok(f"{skill}: up to date")
                continue
            if not force:
                ok(f"{skill}: kept the existing LOCAL.md (--force rewrites it; the old one is backed up)")
                continue
            if not Opt.dry:
                shutil.copy2(dest, dest.with_name(f"LOCAL.md.bak-{STAMP}"))
        write_text(dest, text)
        act(f"{skill}: wrote LOCAL.md")


def step_claude_md() -> None:
    section("~/.claude/CLAUDE.md (the kit's global block)")
    body = (KIT / "claude" / "CLAUDE.global.md").read_text(encoding="utf-8").strip()
    block = f"{BLOCK_BEGIN}\n{body}\n{BLOCK_END}"
    f = CLAUDE / "CLAUDE.md"
    old = f.read_text(encoding="utf-8") if f.exists() else ""
    new = replace_block(old, BLOCK_BEGIN, BLOCK_END, block)
    if new == old:
        ok("block up to date")
        return
    write_text(f, new)
    act("block written (the rest of the file, e.g. the Roblox kit's block, is untouched)")


def _merge_missing(dst: dict, src: dict) -> list:
    added = []
    for k, v in src.items():
        if k.startswith("_"):
            continue
        if k not in dst:
            dst[k] = v
            added.append(k)
        elif isinstance(v, dict) and isinstance(dst[k], dict):
            added += [f"{k}.{x}" for x in _merge_missing(dst[k], v)]
    return added


def step_settings() -> None:
    section("~/.claude/settings.json (kit preferences, missing keys only)")
    f = CLAUDE / "settings.json"
    try:
        cur = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
    except ValueError:
        warn(f"{f} is not valid JSON: left alone")
        return
    added = _merge_missing(cur, json.loads((KIT / "claude" / "settings.json").read_text(encoding="utf-8")))
    if not added:
        ok("nothing to add")
        return
    write_text(f, json.dumps(cur, indent=2) + "\n")
    act("added " + ", ".join(added))


# ----------------------------------------------------------------------------- plugins and MCP


def step_plugins() -> None:
    section("Claude Code plugins")
    c = tool("claude")
    if not c:
        bad("claude CLI not found (install step 'claude')")
        return
    markets = out([c, "plugin", "marketplace", "list"])
    plugins = out([c, "plugin", "list"])
    for p in M["plugins"]:
        if p["source"] == "account" and not Opt.optional:
            info(f"{p['id']}: comes with the Claude account in the app (Customize > Plugins); "
                 "CLI install only with --with-optional")
            continue
        if p["marketplace"] not in markets and f" {p['marketplace_name']}\n" not in markets + "\n":
            run([c, "plugin", "marketplace", "add", p["marketplace"]])
        if p["id"] in plugins:
            ok(p["id"])
            continue
        run([c, "plugin", "install", p["id"], "--scope", "user"])


def mcp_config() -> dict:
    try:
        return json.loads(CLAUDE_JSON.read_text(encoding="utf-8")).get("mcpServers", {}) or {}
    except (OSError, ValueError):
        return {}


def _fill(s: str) -> str:
    s = s.replace("{premiere}", M["premiere"]["version"]).replace("{KIT}", KIT.as_posix())
    # "{tool}" = that tool's absolute path: GUI-launched Claude on macOS may not have the shell's PATH
    return re.sub(r"\{(\w+)\}", lambda m: which(m.group(1)) or m.group(1), s)


def mcp_spec(name: str):
    spec = M["mcp"][name].get(Opt.plat)
    if not spec:
        return None
    return _fill(spec["command"]), [_fill(a) for a in spec["args"]], dict(M["mcp"][name].get("env", {}))


def step_mcp() -> None:
    section("MCP servers (user scope)")
    c = tool("claude")
    if not c:
        bad("claude CLI not found (install step 'claude')")
        return
    cfg = mcp_config()
    for name, s in M["mcp"].items():
        if s.get("optional") and not Opt.optional and name not in cfg:
            info(f"{name}: optional, not registered (--with-optional)")
            continue
        if s.get("needs") == "premiere" and not premiere_installs():
            info(f"{name}: Premiere Pro not installed, not registered")
            continue
        spec = mcp_spec(name)
        if not spec:
            warn(f"{name}: no recipe for {Opt.plat}")
            continue
        cmd, args, env = spec
        cur = cfg.get(name) or {}
        if cur.get("command") == cmd and list(cur.get("args") or []) == args and (cur.get("env") or {}) == env:
            ok(f"{name}: {_shown([cmd, *args])}")
            continue
        if cur:
            run([c, "mcp", "remove", name, "-s", "user"], check=False, capture=True)
        envs = [x for k, v in env.items() for x in ("-e", f"{k}={v}")]
        run([c, "mcp", "add", "-s", "user", name, *envs, "--", cmd, *args], capture=True)
        act(f"{name}: registered {_shown([cmd, *args])}")
    for name, owner in M["not_ours"].items():
        if name in cfg:
            info(f"{name}: present, owned by {owner}")


# ----------------------------------------------------------------------------- env


def env_values() -> dict:
    return {"SHORTS_KIT": str(KIT), "SHORTS_HOME": str(P.home), "SHORTS_AI_HOME": str(P.ai)}


def _profile() -> Path:
    # Login shells read ~/.zprofile AFTER /etc/zprofile's path_helper, and the Claude app reads the login
    # shell's exports when it starts. Never ~/.zshenv (it runs for every zsh and loses the PATH order).
    return HOME / ".zprofile"


def _profile_value(name: str) -> str:
    f = _profile()
    if not f.exists():
        return ""
    m = re.search(rf"^export {name}='([^']*)'", f.read_text(encoding="utf-8"), re.M)
    return m.group(1) if m else ""


def profile_block(vals: dict) -> str:
    brew = "/opt/homebrew" if mac_arm() else "/usr/local"
    prefixes = " ".join([M["keychain_service_prefix"], *M.get("keychain_also_read", [])])
    lines = [SH_BEGIN, "typeset -U path PATH"]
    lines += [f"export {k}='{v}'" for k, v in vals.items()]
    lines += [
        f'for _d in "{brew}/bin" "{brew}/opt/node@22/bin" "$HOME/.local/bin"; do',
        '  [ -d "$_d" ] && path=("$_d" $path)',
        "done",
        "# Secrets come from the login Keychain (setup/secrets/set-secret.sh NAME). No value is ever written here.",
        f"for _k in {' '.join(M['secrets'])}; do",
        '  [ -n "${(P)_k}" ] && continue',
        f"  for _p in {prefixes}; do",
        '    _v="$(/usr/bin/security find-generic-password -a "$USER" -s "$_p$_k" -w 2>/dev/null)" && [ -n "$_v" ] && { export "$_k=$_v"; break; }',
        "  done",
        "done",
        "unset _d _k _p _v",
        SH_END,
    ]
    return "\n".join(lines)


def step_env() -> None:
    section("environment variables (non-secret)")
    vals = env_values()
    for d in (P.home, P.ai):
        if not d.exists():
            act(f"create {d}")
            if not Opt.dry:
                d.mkdir(parents=True, exist_ok=True)
    if win():
        changed = False
        for k, v in vals.items():
            if win_user_env(k) == v:
                ok(k)
                continue
            act(f"set {k} = {v}")
            if not Opt.dry:
                win_set_user_env(k, v)
            changed = True
        if changed and not Opt.dry:
            win_broadcast_env()
            say("        New values reach programs started from now on: restart the Claude app.")
    else:
        f = _profile()
        old = f.read_text(encoding="utf-8") if f.exists() and REAL_PLAT != "windows" else ""
        new = replace_block(old, SH_BEGIN, SH_END, profile_block(vals))
        if new == old:
            ok(f"{f} block up to date")
        else:
            write_text(f, new)
            if not Opt.dry:
                act(f"wrote the kit block in {f} (open a new terminal, and quit + reopen the Claude app with Cmd+Q)")


STEPS = [
    ("tools", step_tools), ("claude", step_claude), ("venvs", step_venvs), ("models", step_models),
    ("remotion", step_remotion), ("fonts", step_fonts), ("premiere", step_premiere), ("link", step_link),
    ("local-md", step_local_md), ("claude-md", step_claude_md), ("settings", step_settings),
    ("plugins", step_plugins), ("mcp", step_mcp), ("env", step_env),
]


# ============================================================================= doctor


class Doc:
    def __init__(self) -> None:
        self.rows: list = []

    def add(self, level: str, area: str, msg: str) -> None:
        self.rows.append((level, area, msg))
        tag = {"ok": "  ok  ", "warn": "  WARN", "fail": "  FAIL", "info": "  info"}[level]
        say(f"{tag}  {area:<10} {msg}")


def _tool_version(exe):
    return version_of(out([exe, "--version"], timeout=120)) if exe else None


def kit_repo_slug():
    url = out(["git", "-C", KIT, "remote", "get-url", "origin"])
    m = re.search(r"github\.com[:/]([^/]+/[^/.]+?)(?:\.git)?$", url)
    return m.group(1) if m else None


def cmd_doctor(quick: bool = False) -> int:
    d = Doc()
    section(f"doctor ({Opt.plat}{', CI' if Opt.ci else ''})")
    # kit
    ver = (KIT / "VERSION").read_text().strip() if (KIT / "VERSION").exists() else "?"
    d.add("ok", "kit", f"v{ver} at {KIT}; repo {kit_repo_slug() or 'no GitHub remote'}")
    dirty = out(["git", "-C", KIT, "status", "--porcelain"])
    if dirty:
        d.add("info", "kit", f"{len(dirty.splitlines())} uncommitted change(s): commit them (see CLAUDE.md in the kit)")
    # tools
    for exe in ("git", "gh", "uv", "ffmpeg", "ffprobe", "npm", "npx"):
        hit = which(exe)
        d.add("ok" if hit else "fail", "tool", f"{exe}: {hit or 'not found (install --only tools)'}")
    gh = which("gh")
    if gh and not Opt.ci:
        authed = run([gh, "auth", "status"], check=False, capture=True, probe=True).returncode == 0
        d.add("ok" if authed else "fail", "tool", "gh logged in" if authed else "gh not logged in: gh auth login")
    nv = _tool_version(which("node"))
    d.add("ok" if nv and nv[0] >= M["node_min_major"] else "fail", "tool", f"node {vstr(nv)} (need {M['node_engines']})")
    pv = sys.version_info[:3]
    d.add("ok" if pv[:2] >= tuple(M["python"]["min"]) else "warn", "tool", f"python {vstr(pv)} runs kit.py")
    c = claude_exe()
    d.add("ok" if c else "fail", "claude", out([c, "--version"]) if c else "CLI not found (install --only claude)")
    # venvs
    for name, v in M["venvs"].items():
        py = venv_python(name)
        if not py.exists():
            d.add("fail" if v["required"] else "info", "venv", f"{name}: missing ({py}){'' if v['required'] else ', optional'}")
            continue
        req = req_file(name)
        miss = [] if quick else missing_packages(py, req)
        imp = run([py, "-c", f"import {v['imports']}"], check=False, capture=True, probe=True, timeout=180).returncode == 0 \
            if not quick else True
        d.add("ok" if imp and not miss else "fail", "venv",
              f"{name}: {req.name}" + (f"; off-pin: {', '.join(miss[:6])}" if miss else "") + ("" if imp else "; imports FAIL"))
        if name == "whisper" and not quick and imp:
            n = out([py, "-c", "import ctranslate2; print(ctranslate2.get_cuda_device_count())"], timeout=120)
            d.add("ok" if n not in ("", "0") or not has_nvidia() else "warn", "venv",
                  f"whisper: {'CUDA devices ' + n if n not in ('', '0') else 'CPU mode (int8)'}")
    # models
    k = M["models"]["kokoro"]
    kd = Path(P.fmt(k["dest"]))
    kok = all((kd / n).exists() and (kd / n).stat().st_size == f["bytes"] for n, f in k["files"].items())
    d.add("ok" if kok else ("fail" if venv_python("tts").exists() else "info"), "models",
          f"kokoro {'present' if kok else 'missing'} ({kd})")
    # remotion
    have = remotion_installed(P.remotion)
    d.add("ok" if have == M["remotion"]["version"] else "fail", "remotion",
          f"template node_modules: remotion {have or 'not installed'} (pin {M['remotion']['version']})")
    # fonts
    if Opt.plat != "linux":
        miss_f = [f["family"] for f, src in kit_fonts() if not (font_dir() / src.name).exists()]
        d.add("warn" if miss_f else "ok", "fonts", f"missing for this user: {', '.join(miss_f)} (kit.py fonts)" if miss_f
              else f"{len(kit_fonts())} kit fonts installed")
    # premiere
    if Opt.ci:
        d.add("info", "premiere", "skipped in CI")
    elif not premiere_installs():
        d.add("info", "premiere", "Premiere Pro not installed (optional; Creative Cloud by hand)")
    else:
        bv, pin = bridge_version(), M["premiere"]["version"]
        d.add("ok" if bv == pin else "fail", "premiere", f"CEP bridge {bv or 'missing'} vs server pin {pin}"
              + ("" if bv == pin else " (install --only premiere)"))
        dm = debug_mode_missing()
        d.add("warn" if dm else "ok", "premiere", f"PlayerDebugMode missing for {', '.join(dm)}" if dm else "PlayerDebugMode set")
    # links
    pairs = link_pairs()
    unlinked = [dst for src, dst in pairs if not points_to(dst, src)]
    if unlinked:
        d.add("fail", "link", f"{len(unlinked)} of {len(pairs)} not linked to the kit (kit.py link), e.g. "
              + ", ".join(str(x) for x in unlinked[:3]))
    else:
        d.add("ok", "link", f"{len(kit_skills())} skills linked; agents in {len(channels())} channel(s)")
    if REAL_PLAT == "windows" and OLD_PROJECT_SKILLS.is_dir():
        d.add("info", "link", f"old project skill copies at {OLD_PROJECT_SKILLS}: work in channel folders instead")
    # LOCAL.md, CLAUDE.md, settings
    miss_l = [t.name[: -len(".LOCAL.md.tmpl")] for t in (SETUP / "local").glob("*.LOCAL.md.tmpl")
              if not (P.skills_src / t.name[: -len(".LOCAL.md.tmpl")] / "LOCAL.md").exists()]
    d.add("fail" if miss_l else "ok", "local-md", f"missing: {', '.join(miss_l)}" if miss_l else "LOCAL.md present")
    cm = CLAUDE / "CLAUDE.md"
    has_block = cm.exists() and BLOCK_BEGIN in cm.read_text(encoding="utf-8")
    d.add("ok" if has_block else "fail", "claude-md", "kit block present" if has_block else "kit block missing (install --only claude-md)")
    # plugins
    try:
        enabled = json.loads((CLAUDE / "settings.json").read_text(encoding="utf-8")).get("enabledPlugins", {})
    except (OSError, ValueError):
        enabled = {}
    for p in M["plugins"]:
        if p["source"] == "account" and not enabled.get(p["id"]):
            d.add("info", "plugin", f"{p['id'].split('@')[0]}: check in the app (Customize > Plugins)")
        else:
            d.add("ok" if enabled.get(p["id"]) else "warn", "plugin", f"{p['id']} {'enabled' if enabled.get(p['id']) else 'not enabled'}")
    # mcp
    cfg = mcp_config()
    for name, s in M["mcp"].items():
        spec, cur = mcp_spec(name), cfg.get(name)
        if not cur and (s.get("optional") or (s.get("needs") == "premiere" and not premiere_installs())):
            d.add("info", "mcp", f"{name}: not registered (optional or Premiere absent)")
        elif not cur:
            d.add("fail", "mcp", f"{name} not registered (install --only mcp)")
        elif spec and (cur.get("command") != spec[0] or list(cur.get("args") or []) != spec[1]):
            d.add("warn", "mcp", f"{name} registered with a different command than the manifest (install --only mcp)")
        else:
            d.add("ok", "mcp", f"{name} registered")
    for name, owner in M["not_ours"].items():
        if name in cfg:
            d.add("info", "mcp", f"{name}: present (owned by {owner})")
    # connectors (cannot be seen from Python)
    names = ", ".join(x["name"] for x in M["connectors"] if x["required"])
    d.add("info", "connector", f"{names}: check in the app (Settings > Connectors), then session_connectors_status")
    # env
    for k in M["env"]:
        v = os.environ.get(k) or win_user_env(k) or (_profile_value(k) if REAL_PLAT != "windows" else "")
        d.add("ok" if v else "fail", "env", f"{k} {'= ' + v if v else 'NOT set (install --only env, then restart the app)'}")
    # secrets: presence only
    for k, s in M["secrets"].items():
        d.add("ok" if secret_value(k) else ("warn" if s["level"] == "recommended" else "info"), "secret",
              f"{k}: {'set' if secret_value(k) else 'not set'} ({s['level']})")
    # hardware
    try:
        root = next(p for p in (P.ai, *P.ai.parents) if p.exists())
        free = shutil.disk_usage(root).free / 2**30
        d.add("ok" if free >= 20 else "warn", "hardware", f"{free:.0f} GB free at {root} (want 20+)")
    except (StopIteration, OSError):
        pass
    if REAL_PLAT == Opt.plat:
        gpu = out([which("nvidia-smi"), "--query-gpu=name,driver_version", "--format=csv,noheader"]) if which("nvidia-smi") else ""
        d.add("info", "hardware", f"GPU {gpu}" if gpu else "no NVIDIA GPU: whisper on the CPU")
    fails = sum(1 for r in d.rows if r[0] == "fail")
    warns = sum(1 for r in d.rows if r[0] == "warn")
    say(f"\n  {fails} FAIL, {warns} WARN, {sum(1 for r in d.rows if r[0] == 'ok')} ok")
    return 1 if fails and not Opt.ci else 0  # --ci: the table is the result


# ============================================================================= status, sync


def cmd_status() -> int:
    section("kit status")
    ver = (KIT / "VERSION").read_text().strip() if (KIT / "VERSION").exists() else "?"
    say(f"  version {ver}, {KIT}")
    say(f"  branch  {out(['git', '-C', KIT, 'rev-parse', '--abbrev-ref', 'HEAD']) or '?'}")
    counts = out(["git", "-C", KIT, "rev-list", "--left-right", "--count", "@{u}...HEAD"])
    if counts:
        behind, ahead = counts.split()
        say(f"  remote  {ahead} commit(s) to push, {behind} to pull (as of the last fetch)")
    dirty = out(["git", "-C", KIT, "status", "--porcelain"]).splitlines()
    say(f"  edits   {len(dirty)} uncommitted file(s)" + "".join(f"\n          {x}" for x in dirty[:15]))
    pairs = link_pairs()
    say(f"  links   {sum(points_to(dst, src) for src, dst in pairs)}/{len(pairs)} (skills + channel agents)")
    say(f"  home    {P.home} ({len(channels())} channel(s)); machine files {P.ai}")
    return 0


def cmd_sync() -> int:
    section("sync the kit")
    if out(["git", "-C", KIT, "status", "--porcelain"]):
        warn("the kit has uncommitted changes: commit them first (`git -C <kit> add -A && git commit`), then sync")
        return 1
    run(["git", "-C", KIT, "pull", "--ff-only"])
    step_link()
    step_local_md()
    step_claude_md()
    return cmd_doctor(quick=True)


# ============================================================================= secrets


def secret_value(name: str):
    v = os.environ.get(name) or win_user_env(name)
    if v:
        return v
    if REAL_PLAT == "darwin" and Path("/usr/bin/security").exists():
        for prefix in [M["keychain_service_prefix"], *M.get("keychain_also_read", [])]:
            r = run(["/usr/bin/security", "find-generic-password", "-a", os.environ.get("USER", ""),
                     "-s", prefix + name, "-w"], check=False, capture=True, probe=True)
            if r.returncode == 0 and (r.stdout or "").strip():
                return r.stdout.strip()
    return None


def _status_of(url: str, headers=None):
    try:
        with http(url, timeout=25, headers=headers) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code
    except (urllib.error.URLError, OSError):
        return None


def validate_secret(name: str, v: str) -> str:
    checks = {
        "ELEVENLABS_API_KEY": ("https://api.elevenlabs.io/v1/user", {"xi-api-key": v},
                               "REJECTED, or the key lacks the User read permission"),
        "HF_TOKEN": ("https://huggingface.co/api/whoami-v2", {"Authorization": f"Bearer {v}"}, "REJECTED"),
        "PEXELS_API_KEY": ("https://api.pexels.com/v1/curated?per_page=1", {"Authorization": v}, "REJECTED"),
        "FREESOUND_API_KEY": ("https://freesound.org/apiv2/search/text/?query=click&page_size=1",
                              {"Authorization": f"Token {v}"}, "REJECTED"),
    }
    if name not in checks:  # Smithsonian and Pixabay take the key in the URL: not sent from here
        return "set (no online check for this one)"
    url, headers, no = checks[name]
    code = _status_of(url, headers)
    return "valid" if code == 200 else (f"{no} ({code})" if code in (401, 403) else f"inconclusive ({code})")


def cmd_secrets(action: str, only) -> int:
    section("secrets (values are never shown)")
    how = "setup\\secrets\\set-secret.ps1 -Name NAME" if win() else "setup/secrets/set-secret.sh NAME"
    for name, s in M["secrets"].items():
        if only and name != only:
            continue
        v = secret_value(name)
        line = f"{name:<20} {'set' if v else 'not set':<8} {s['level']:<12} {s['why']}"
        if action == "check" and v:
            line += f"\n                       check: {validate_secret(name, v)}"
        say("  " + line)
    say(f"\n  Set or replace one yourself, in a terminal: {how}")
    return 0


# ============================================================================= new channel


def slugify(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-") or "channel"


def _fill_text(src: Path, vals: dict):
    try:
        text = src.read_text(encoding="utf-8")
    except (UnicodeDecodeError, OSError):
        return None
    for k, v in vals.items():
        text = text.replace(k, v)
    return text


def cmd_new_channel(name: str, slug) -> int:
    if not name.strip() or re.search(r'[<>:"/\\|?*]', name):
        raise KitError(f"not a usable folder name: {name!r}")
    slug = slug or slugify(name)
    dest = P.home / name
    section(f"new channel '{name}' (slug {slug}) -> {dest}")
    vals = {"{{NAME}}": name, "{{CHANNEL_NAME}}": name, "{{SLUG}}": slug, "{{SHORTS_KIT}}": KIT.as_posix()}
    skip = {"node_modules", "out", "build", "build2", ".remotion", "__pycache__"}
    plan = [(KIT / "template" / "channel", dest), (P.remotion, dest / "remotion")]
    added = kept = 0
    for root, target in plan:
        if not root.is_dir():
            warn(f"{root} missing: skipped")
            continue
        for src in sorted(root.rglob("*")):
            rel = src.relative_to(root)
            if not src.is_file() or set(rel.parts) & skip:
                continue
            out_rel = rel.with_name(rel.name[:-5]) if rel.name.endswith(".tmpl") else rel
            dst = target / out_rel
            if dst.exists():
                kept += 1
                continue
            added += 1
            if Opt.dry:
                act(f"(dry run) add {dst}")
                continue
            dst.parent.mkdir(parents=True, exist_ok=True)
            text = _fill_text(src, vals)
            if text is None:
                shutil.copy2(src, dst)
            else:
                dst.write_text(text, encoding="utf-8", newline="\n")
    ok(f"{added} file(s) added, {kept} already there (a rerun only adds what is missing)")
    if not Opt.dry:
        for sub in ("videos", "research", "assets"):
            (dest / sub).mkdir(parents=True, exist_ok=True)
    if not (dest / ".git").exists():
        git = which("git")
        if git:
            run([git, "init", "-q", dest])
            act("git init (local only: no remote until the owner says)")
        else:
            warn("git not found: run `git init` in the channel later")
    if P.agents_src.is_dir():
        link_one(P.agents_src, dest / ".claude" / "agents")
    say(f"""
  Next (with the owner): fill {dest / 'CHANNEL.md'}, brand.json, voice.json and posting.json.
  Remotion: `npm ci` in {dest / 'remotion'} (fast: the template warmed the npm cache).""")
    return 0


# ============================================================================= main


def manual_steps() -> str:
    py = "python" if win() else "python3"
    sec = "setup\\secrets\\set-secret.ps1 -Name ELEVENLABS_API_KEY" if win() else "setup/secrets/set-secret.sh ELEVENLABS_API_KEY"
    conn = ", ".join(x["name"] for x in M["connectors"] if x["required"])
    opt = ", ".join(x["name"] for x in M["connectors"] if not x["required"])
    return f"""
== what only you can do (once per machine) ==
  1. Sign in to the Claude app, and run `claude` once in a terminal to sign in the CLI.
  2. Claude app > Settings > Connectors: {conn} connected (optional: {opt}).
     Then ask the agent to run session_connectors_status: every one must say "connected".
  3. Account plugins: check superpowers and frontend-design in the app (Customize > Plugins).
  4. GitHub: `gh auth login`, `gh auth setup-git`, and git user.name / user.email.
  5. Premiere Pro (Creative Cloud sign-in), then `{py} setup/kit.py install --only premiere,mcp`,
     then in Premiere: Window > Extensions > MCP Bridge once.
  6. Buffer web: the YouTube and Instagram (business) channels connected to your Buffer organisation.
  7. ElevenLabs: a paid plan before any take that will be posted (free-plan audio is not for commercial use).
  8. Keys, typed by you (hidden input, never shown): {sec}
     (recommended; the optional ones are listed by `{py} setup/kit.py secrets`).
  9. Quit the Claude app completely and reopen it (Mac: Cmd+Q), then: {py} setup/kit.py doctor
 10. A channel: {py} setup/kit.py new-channel "<Name>", then fill CHANNEL.md, brand.json, voice.json and
     posting.json with the agent.
"""


def main(argv=None) -> int:
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--yes", action="store_true", help="do not ask before installing")
    common.add_argument("--dry-run", action="store_true", help="print what would happen, change nothing")
    common.add_argument("--ci", action="store_true", help="non-interactive test run (doctor reports, exits 0)")
    common.add_argument("--as-platform", choices=["windows", "darwin", "linux"], help="with --dry-run: plan for another OS")
    ap = argparse.ArgumentParser(prog="kit.py", description=__doc__.split("\n")[0], parents=[common])
    # flags may go before or after the command; SUPPRESS stops the subcommand's defaults wiping the global ones
    for a in common._actions:
        a.default = argparse.SUPPRESS
    sub = ap.add_subparsers(dest="cmd", required=True)
    i = sub.add_parser("install", parents=[common])
    i.add_argument("--only", help="comma list of steps")
    i.add_argument("--skip", help="comma list of steps")
    i.add_argument("--replace", action="store_true", help="back up and replace real skill folders when linking")
    i.add_argument("--with-optional", dest="with_optional", action="store_true",
                   help="also the tts venv, model pre-downloads, account plugins via CLI and optional MCP servers")
    sub.add_parser("doctor", parents=[common])
    sub.add_parser("status", parents=[common])
    sub.add_parser("sync", parents=[common])
    lk = sub.add_parser("link", parents=[common])
    lk.add_argument("--replace", action="store_true")
    sub.add_parser("unlink", parents=[common])
    lm = sub.add_parser("local-md", parents=[common])
    lm.add_argument("--force", action="store_true")
    s = sub.add_parser("secrets", parents=[common])
    s.add_argument("action", nargs="?", choices=["status", "check"], default="status")
    s.add_argument("name", nargs="?")
    nc = sub.add_parser("new-channel", parents=[common])
    nc.add_argument("name")
    nc.add_argument("--slug")
    sub.add_parser("fonts", parents=[common])
    args = ap.parse_args(argv)
    for k, v in dict(yes=False, dry_run=False, ci=False, as_platform=None).items():
        args.__dict__.setdefault(k, v)  # set_defaults() would reset the shared actions

    Opt.dry, Opt.ci = args.dry_run, args.ci
    Opt.yes = args.yes or args.ci
    Opt.replace = getattr(args, "replace", False)
    Opt.optional = getattr(args, "with_optional", False)
    if args.as_platform:
        if not args.dry_run:
            ap.error("--as-platform needs --dry-run")
        Opt.plat = args.as_platform
    global P
    P = Paths()
    try:
        if args.cmd == "install":
            names = [n for n, _ in STEPS]
            only = [x.strip() for x in (args.only or "").split(",") if x.strip()]
            skip = [x.strip() for x in (args.skip or "").split(",") if x.strip()]
            for x in only + skip:
                if x not in names:
                    ap.error(f"unknown step {x!r}; steps: {', '.join(names)}")
            say(f"Shorts Kit setup on {Opt.plat} ({'dry run' if Opt.dry else 'live'}): {KIT}")
            say(f"  SHORTS_HOME {P.home} | SHORTS_AI_HOME {P.ai}")
            simulated = Opt.plat != REAL_PLAT
            for name, fn in STEPS:
                if (only and name not in only) or name in skip:
                    continue
                try:
                    fn()
                except KitError as e:
                    if not simulated:
                        raise
                    bad(f"{e}  (simulated {Opt.plat}: this machine cannot run it; going on)")
            if not only:
                rc = cmd_doctor()
                say(manual_steps())
                return rc
            return 0
        if args.cmd == "doctor":
            return cmd_doctor()
        if args.cmd == "status":
            return cmd_status()
        if args.cmd == "sync":
            return cmd_sync()
        if args.cmd == "link":
            return 1 if step_link() else 0
        if args.cmd == "unlink":
            cmd_unlink()
            return 0
        if args.cmd == "local-md":
            step_local_md(args.force)
            return 0
        if args.cmd == "secrets":
            return cmd_secrets(args.action, args.name)
        if args.cmd == "new-channel":
            return cmd_new_channel(args.name, args.slug)
        if args.cmd == "fonts":
            step_fonts()
            return 0
    except KitError as e:
        bad(str(e))
        return 2
    except KeyboardInterrupt:
        bad("interrupted")
        return 130
    return 0


if __name__ == "__main__":
    sys.exit(main())
