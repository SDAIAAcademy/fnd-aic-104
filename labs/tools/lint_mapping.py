# /// script
# requires-python = ">=3.11"
# ///
"""Check an ethics mapping (and, optionally, a disclosure) for Lab 2.1.

    uv run tools/lint_mapping.py my_mapping.csv
    uv run tools/lint_mapping.py my_mapping.csv --disclosure my_disclosure.md

Mapping: the seven principles of SDAIA's AI Ethics Principles, each with the risk in this build,
a build check, the evidence the check leaves, an owner and a reviewer who is not the owner.
Disclosure: the four headings of the template are kept, each section has text, and the whole
is at most 150 words. Whether each sentence is true of the build pack is for you and your
reviewer to check: no script can.
"""
from __future__ import annotations

import argparse
import csv
import re
import sys
from pathlib import Path

PRINCIPLES = ["Fairness", "Privacy & Security", "Humanity", "Social & Environmental Benefits",
              "Reliability & Safety", "Transparency & Explainability", "Accountability & Responsibility"]
HEADINGS = ["What the assistant does", "Who decides", "What it reads, and where your data goes",
            "How to reach a person or object"]


def lint_mapping(path: Path) -> list[str]:
    with path.open(encoding="utf-8") as f:
        rows = {(r.get("principle") or "").strip(): r for r in csv.DictReader(f)}
    problems = []
    for p in PRINCIPLES:
        r = rows.get(p)
        if not r:
            problems.append(f"{p}: missing")
            continue
        for col in ("risk_here", "build_check", "evidence", "owner", "reviewer"):
            if not (r.get(col) or "").strip():
                problems.append(f"{p}: {col} is empty")
        owner, reviewer = (r.get("owner") or "").strip().lower(), (r.get("reviewer") or "").strip().lower()
        if owner and owner == reviewer:
            problems.append(f"{p}: the reviewer must not be the owner (segregation of duties)")
    for extra in set(rows) - set(PRINCIPLES):
        problems.append(f"{extra!r}: not one of the seven principle names")
    return problems


def lint_disclosure(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    body = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    problems = []
    sections = re.split(r"^## ", body, flags=re.M)[1:]
    found = {s.splitlines()[0].strip(): "\n".join(s.splitlines()[1:]).strip() for s in sections}
    for h in HEADINGS:
        if h not in found:
            problems.append(f"disclosure: heading missing: {h}")
        elif not found[h]:
            problems.append(f"disclosure: section is empty: {h}")
    words = len(re.findall(r"\w+", "\n".join(found.values())))
    if words > 150:
        problems.append(f"disclosure: {words} words; keep it to 150")
    return problems


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("mapping")
    ap.add_argument("--disclosure")
    a = ap.parse_args()
    if not Path(a.mapping).exists():
        print(f"no such file: {Path(a.mapping).name}")
        return 2
    problems = lint_mapping(Path(a.mapping))
    if a.disclosure:
        problems += lint_disclosure(Path(a.disclosure))
    for p in problems:
        print(p)
    print(f"mapping{' and disclosure' if a.disclosure else ''}: {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
