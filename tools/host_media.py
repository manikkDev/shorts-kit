"""host_media.py - host a finished short on a public GitHub repo so Buffer can fetch it by URL.
venv: none (stdlib; needs git and the GitHub CLI `gh`, logged in)

  Publish: python -I host_media.py --channel <channel dir> --file <video.mp4> --name <slug>
           -> copies the mp4 to media/<slug>.mp4 in the clone, commits, pushes, prints the raw URL,
              then HEAD-checks it until it returns 200.
  Prune:   python -I host_media.py --channel <channel dir> --prune <slug> [<slug> ...]
           -> removes those files and rebuilds main as ONE commit, so deleted videos leave no history.
  Add --dry-run to print every step without cloning, committing or pushing.

Repo: --repo owner/name, else "hosting_repo" in <channel>/posting.json.
Clone: --clone-dir, else "hosting_clone" in posting.json, else $SHORTS_AI_HOME/hosting/<name> (machine-local).
Copies the video; never moves or changes the original. Prune only after BOTH posts are "sent" in Buffer.
Port of the original decoded_host.ps1.
"""
import argparse, json, os, shutil, subprocess, sys, time, urllib.error, urllib.request

MAX_MB = 95  # GitHub refuses files over 100 MB


def run(cmd, cwd, dry):
    print(("DRY  " if dry else "RUN  ") + " ".join(cmd))
    if not dry:
        subprocess.run(cmd, cwd=cwd, check=True)


def find_gh():
    gh = shutil.which("gh") or r"C:\Program Files\GitHub CLI\gh.exe"
    if not os.path.exists(gh) and not shutil.which("gh"):
        sys.exit("gh (GitHub CLI) not found. Install and log in first (ask the owner).")
    return gh


def head_ok(url, tries=8, wait=5):
    req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "shorts-kit-host-media/1.0"})
    for i in range(tries):  # the raw CDN can lag a few seconds behind a push
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                if r.status == 200:
                    return r.headers.get("Content-Length")
        except urllib.error.HTTPError as e:
            if e.code != 404:
                raise
        time.sleep(wait)
    return None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--channel", help="channel folder holding posting.json")
    ap.add_argument("--repo", help="owner/name of the public hosting repo")
    ap.add_argument("--clone-dir", help="local clone of the hosting repo")
    ap.add_argument("--file", help="mp4 to publish")
    ap.add_argument("--name", help="slug; the file becomes media/<slug>.mp4")
    ap.add_argument("--prune", nargs="+", metavar="SLUG", help="slugs to remove after both posts are sent")
    ap.add_argument("--dry-run", action="store_true", help="print the steps, change nothing")
    a = ap.parse_args()
    if not a.file and not a.prune:
        ap.error("give --file + --name, or --prune")
    if a.file and not a.name:
        ap.error("--name is required with --file")

    cfg = {}
    if a.channel:
        with open(os.path.join(a.channel, "posting.json"), encoding="utf-8") as f:
            cfg = json.load(f)
    repo = a.repo or cfg.get("hosting_repo")
    if not repo or "/" not in repo:
        sys.exit('No hosting repo: pass --repo owner/name or set "hosting_repo" in posting.json')
    clone = a.clone_dir or cfg.get("hosting_clone")
    if not clone:
        home = os.environ.get("SHORTS_AI_HOME")
        if not home:
            sys.exit("No clone dir: pass --clone-dir, set hosting_clone in posting.json, or set SHORTS_AI_HOME")
        clone = os.path.join(home, "hosting", repo.split("/", 1)[1])
    clone = os.path.abspath(clone)
    dry = a.dry_run

    src = None
    if a.file:
        src = os.path.abspath(a.file)
        if not os.path.isfile(src):
            sys.exit(f"Not a file: {src}")
        mb = os.path.getsize(src) / 2**20
        if mb > MAX_MB:
            sys.exit(f"File is {mb:.0f} MB; GitHub allows 100 MB. Make the posting copy smaller first.")
        print(f"File: {src} ({mb:.1f} MB)")

    if not os.path.isdir(os.path.join(clone, ".git")):
        if not dry:
            os.makedirs(os.path.dirname(clone), exist_ok=True)
        run([find_gh(), "repo", "clone", repo, clone, "--", "--depth", "1"], None, dry)
    # The clone is only a mirror of what is hosted, and --prune force-pushes a new history,
    # so follow origin exactly instead of pull --ff-only (which fails on the other machine after a prune).
    run(["git", "fetch", "-q", "--depth", "1", "origin", "main"], clone, dry)
    run(["git", "reset", "-q", "--hard", "origin/main"], clone, dry)
    media = os.path.join(clone, "media")

    if src:
        dest = os.path.join(media, f"{a.name}.mp4")
        print(("DRY  " if dry else "COPY ") + f"{src} -> {dest}")
        if not dry:
            os.makedirs(media, exist_ok=True)
            shutil.copy2(src, dest)
        run(["git", "add", f"media/{a.name}.mp4"], clone, dry)
        run(["git", "commit", "-q", "-m", f"Add {a.name}"], clone, dry)
        run(["git", "push", "-q", "origin", "HEAD:main"], clone, dry)
        url = f"https://raw.githubusercontent.com/{repo}/main/media/{a.name}.mp4"
        print(url)
        if dry:
            print("DRY  would HEAD-check the URL for 200")
        else:
            size = head_ok(url)
            if not size:
                sys.exit(f"URL did not return 200 after waiting: {url}  (do NOT schedule; check the repo is public)")
            print(f"HTTP 200, {int(size) / 2**20:.1f} MB")

    if a.prune:
        for n in a.prune:
            p = os.path.join(media, f"{n}.mp4")
            print(("DRY  " if dry else "DEL  ") + p + ("" if dry or os.path.exists(p) else "  (not there)"))
            if not dry and os.path.exists(p):
                os.remove(p)
        # Rebuild main as one commit so deleted videos leave no history (keeps the repo under GitHub's size limits).
        run(["git", "checkout", "-q", "--orphan", "fresh"], clone, dry)
        run(["git", "add", "-A"], clone, dry)
        run(["git", "commit", "-q", "--allow-empty", "-m", "Pending videos only"], clone, dry)
        run(["git", "branch", "-D", "main"], clone, dry)
        run(["git", "branch", "-m", "main"], clone, dry)
        run(["git", "push", "-q", "-f", "origin", "main"], clone, dry)
        print("Pruned: " + ", ".join(a.prune))


if __name__ == "__main__":
    main()
