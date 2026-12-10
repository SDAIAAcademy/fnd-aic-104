# /// script
# requires-python = ">=3.11"
# ///
"""A small secret scanner for Lab 1.4: the tracked files of a repository and its whole history.

    uv run tools/scan_secrets.py <repository> [--report before.txt]

Three ideas taken from established scanners such as gitleaks: rules for known key shapes, rules
for a secret assigned to a suspicious name, and a scan of every commit, not only the files you
see. Values are never printed in full: each finding shows four characters and a fingerprint, so
the report can be pasted into a tutor or a ticket without leaking the secret again.

A history finding stays in the history after the file is fixed. It is accepted once its
fingerprint is listed in ROTATION.md at the root of the repository, which says the secret was
replaced at its source and the old one revoked. Exit code 1 while the tracked files hold a
secret or the history holds one that is not recorded as rotated.
"""
from __future__ import annotations

import argparse
import hashlib
import re
import subprocess
import sys
from pathlib import Path

RULES = [
    ("hamhim-key", re.compile(r"\bhamhim_(?:live|test)_[A-Za-z0-9]{24,}\b")),
    ("assigned-secret", re.compile(r"(?i)\b[\w-]*(?:api[_-]?key|secret|token|passw(?:or)?d)[\w-]*\s*[:=]\s*[\"']?([^\s\"'#]{12,})")),
]
PLACEHOLDER = re.compile(r"(?i)(environ|getenv|change[-_]?me|your[-_]|example|<|\$\{|xxxx)")


def fingerprint(value: str) -> str:
    return hashlib.sha256(value.encode()).hexdigest()[:10]


def findings_in(text: str) -> list[tuple[str, str]]:
    out = []
    for name, rx in RULES:
        for m in rx.finditer(text):
            value = m.group(1) if m.groups() else m.group(0)
            if PLACEHOLDER.search(m.group(0)):
                continue
            out.append((name, value))
    return out


def run(repo: Path, *args: str) -> str:
    return subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True, encoding="utf-8",
                          errors="replace").stdout


def scan(repo: Path) -> tuple[list[str], list[str], int]:
    lines_tree, lines_hist = [], []
    seen = set()
    for f in run(repo, "ls-files").splitlines():
        p = repo / f
        if not p.is_file():
            continue
        for n, line in enumerate(p.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            for rule, value in findings_in(line):
                if (f, n, value) in seen:
                    continue  # two rules on one value: report it once
                seen.add((f, n, value))
                lines_tree.append(f"tree     {f}:{n}  {rule}  {value[:4]}...  fp={fingerprint(value)}")
    rotated = set()
    rot = repo / "ROTATION.md"
    if rot.exists():
        rotated = set(re.findall(r"fp=([0-9a-f]{10})", rot.read_text(encoding="utf-8")))
    unrotated = 0
    commit, path = "", ""
    for line in run(repo, "log", "-p", "--all", "--format=commit %h").splitlines():
        if line.startswith("commit "):
            commit = line.split()[1]
        elif line.startswith("+++ b/"):
            path = line[6:]
        elif line.startswith("+") and not line.startswith("+++"):
            for rule, value in findings_in(line[1:]):
                fp = fingerprint(value)
                if (fp, path) in seen:
                    continue
                seen.add((fp, path))
                status = "rotated" if fp in rotated else "NOT ROTATED"
                unrotated += fp not in rotated
                lines_hist.append(f"history  {commit} {path}  {rule}  {value[:4]}...  fp={fp}  {status}")
    return lines_tree, lines_hist, unrotated


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("repo")
    ap.add_argument("--report")
    a = ap.parse_args()
    repo = Path(a.repo)
    if not (repo / ".git").exists():
        print(f"{repo.name}: not a git repository")
        return 2
    tree, hist, unrotated = scan(repo)
    out = [*tree, *hist, f"secrets: {len(tree)} in tracked files, {len(hist)} in history ({unrotated} not rotated)"]
    text = "\n".join(out)
    print(text)
    if a.report:
        Path(a.report).write_text(text + "\n", encoding="utf-8")
    return 1 if tree or unrotated else 0


if __name__ == "__main__":
    sys.exit(main())
