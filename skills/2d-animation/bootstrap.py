"""bootstrap.py [--dest DIR] [--force]   put the 2d-animation skill files into the workspace.

The account skill holds the workflow; this script fetches the pinned MIT-licensed source folder
(skill files, scripts, references, character sheets, mouth charts and one-shot example) from GitHub.
    python3 files/tools/2d-animation-bootstrap.py
    python3 files/tools/2d-animation-bootstrap.py --dest custom/dir
Needs git and network access to github.com. Idempotent: run again only when you want to restore files.
"""
import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = "https://github.com/sanskarprajapati/claude-2D-animation.git"
COMMIT = "7a4483b8a42da8a548b5bb510c349a2e7f255b46"


def git(*args, cwd=None):
    subprocess.run(["git", *args], cwd=cwd, check=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dest", default="files/tools/2d-animation", help="target folder in the workspace")
    ap.add_argument("--force", action="store_true", help="replace an existing folder")
    args = ap.parse_args()
    dest = Path(args.dest).resolve()
    marker = dest / ".source-commit"
    if not args.force and marker.exists() and (dest / "SKILL.md").exists() and marker.read_text().strip() == COMMIT:
        print(f"already ready: {dest} @ {COMMIT[:12]}")
        return
    if not shutil.which("git"):
        sys.exit("git is missing; install git or copy skills/2d-animation from the source repo by hand")
    if dest.exists():
        if args.force:
            shutil.rmtree(dest)
        else:
            sys.exit(f"{dest} exists but is not the expected version; rerun with --force to replace it")
    dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="2d-animation-") as td:
        src = Path(td) / "repo"
        try:
            git("init", "-q", str(src))
            git("remote", "add", "origin", REPO, cwd=src)
            git("config", "core.sparseCheckout", "true", cwd=src)
            git("fetch", "--depth", "1", "--filter=blob:none", "origin", COMMIT, cwd=src)
            git("sparse-checkout", "set", "--no-cone", "/skills/2d-animation/", "/LICENSE", cwd=src)
            git("checkout", "-q", "FETCH_HEAD", cwd=src)
        except subprocess.CalledProcessError:
            sys.exit("GitHub download failed. Check network access to github.com and try again.")
        got = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=src, text=True).strip()
        if got != COMMIT:
            sys.exit(f"wrong source version: got {got}, want {COMMIT}")
        shutil.copytree(src / "skills" / "2d-animation", dest)
        shutil.copy2(src / "LICENSE", dest / "LICENSE")
    (dest / ".source-commit").write_text(COMMIT + "\n")
    n = sum(1 for _ in dest.rglob("*") if _.is_file())
    print(f"2d-animation ready in {dest} ({n} files, source {COMMIT[:12]})")


if __name__ == "__main__":
    main()
