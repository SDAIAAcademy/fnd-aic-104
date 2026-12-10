# /// script
# requires-python = ">=3.11"
# ///
"""Setup check for the course: run it from labs/ before Day 1.

    uv run tools/setup_check.py

It prints the versions of Python, git and uv, and reads every case file the labs use. Nothing is
sent anywhere. Lab 1.4 also needs the network once, to install two small packages and to ask a
public advisory database about them.
"""
from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

LABS = Path(__file__).resolve().parents[1]
FILES = ["data/brief.md", "data/handling_rules.md", "data/inventory.csv", "data/register_template.csv",
         "data/complaints.jsonl", "data/complaints_labels.csv", "data/masked_export.csv", "data/public_reviews.csv",
         "data/licences/use.md", "data/licences/licence_register_template.csv", "data/ethics/project_plan.md",
         "data/ethics/pilot_log.csv", "data/ethics/mapping_template.csv", "data/ethics/disclosure_template.md",
         "kit/make_triage_repo.py"]


def version(cmd: list[str]) -> str:
    if not shutil.which(cmd[0]):
        return "MISSING"
    r = subprocess.run(cmd, capture_output=True, text=True)
    return (r.stdout or r.stderr).strip().splitlines()[0]


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    print("python", sys.version.split()[0])
    print("git   ", version(["git", "--version"]))
    print("uv    ", version(["uv", "--version"]))
    missing = [f for f in FILES if not (LABS / f).exists()]
    for f in missing:
        print("missing file:", f)
    lines = sum(1 for _ in (LABS / "data" / "complaints.jsonl").open(encoding="utf-8")) if not missing else 0
    ok = not missing and shutil.which("git") and lines == 400
    print(f"case files: {len(FILES) - len(missing)} of {len(FILES)}; complaints: {lines}")
    print("setup:", "ready" if ok else "NOT ready")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
