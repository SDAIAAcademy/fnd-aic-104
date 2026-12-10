# /// script
# requires-python = ">=3.11"
# ///
"""Build the seeded triage repository for Lab 1.4 in a new folder outside the course.

    uv run kit/make_triage_repo.py ../../hamhim-triage

Three commits with a fixed author (a role on a reserved domain) and fixed dates, so every
participant gets the same commit ids. The repository holds problems on purpose: two secrets, an
unpinned dependency and an outdated one, model output used as a file name, and a log that keeps
complaint text. The key and the password are invented and open nothing.
"""
from __future__ import annotations

import os
import shutil
import subprocess
import sys
from pathlib import Path

LABS = Path(__file__).resolve().parents[1]
SEED = LABS / "kit" / "triage_seed"
COMMITS = [
    ("Start the triage service", ["README.md", "triage.py", "model_client.py", "standin_model.py",
                                  "requirements.txt", "sample_complaints.jsonl"], 1759298400),
    ("Add configuration for the model gateway", ["config.py"], 1759384800),
    ("Add the local environment file", [".env"], 1759471200),
]


def git(repo: Path, *args: str, when: int | None = None) -> str:
    env = dict(os.environ)
    env.update({"GIT_AUTHOR_NAME": "Developer, Hamhim build team", "GIT_AUTHOR_EMAIL": "developer@hamhim.example",
                "GIT_COMMITTER_NAME": "Developer, Hamhim build team", "GIT_COMMITTER_EMAIL": "developer@hamhim.example"})
    if when:
        env["GIT_AUTHOR_DATE"] = env["GIT_COMMITTER_DATE"] = f"{when} +0300"
    out = subprocess.run(["git", *args], cwd=repo, env=env, capture_output=True, text=True)
    if out.returncode:
        raise SystemExit(f"git {' '.join(args)} failed: {out.stderr.strip()}")
    return out.stdout


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    target = Path(sys.argv[1]).resolve()
    course = LABS.parent.resolve()
    if target == course or course in target.parents:
        print("choose a folder outside the course folder: a repository inside another one confuses git")
        return 2
    if target.exists() and any(target.iterdir()):
        print(f"{target.name} exists and is not empty: choose a new folder")
        return 2
    target.mkdir(parents=True, exist_ok=True)
    git(target, "init", "-q", "-b", "main")
    git(target, "config", "core.autocrlf", "false")
    for message, files, when in COMMITS:
        for name in files:
            src = SEED / ("env.seed" if name == ".env" else name)
            shutil.copyfile(src, target / name)
        git(target, "add", *files)
        git(target, "commit", "-q", "-m", message, when=when)
    print(git(target, "log", "--oneline").strip())
    print(f"seeded repository ready: {target.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
