# /// script
# requires-python = ">=3.11"
# ///
"""Check a classification register against Hamhim's rules (labs/data/handling_rules.md).

    uv run tools/lint_register.py my_register.csv

It checks that the register is complete and consistent with the rules. It does not know the
right level of any field: two registers can both pass and still disagree, which is what the
comparison with a neighbour is for.
"""
from __future__ import annotations

import csv
import sys
from pathlib import Path

LABS = Path(__file__).resolve().parents[1]
LEVELS = {"Public", "Restricted", "Secret", "Top Secret"}
DECISIONS = {"external", "in-house", "none"}
YESNO = {"yes", "no"}


def lint(path: Path) -> list[str]:
    with (LABS / "data" / "inventory.csv").open(encoding="utf-8") as f:
        fields = {r["field_id"]: r["field"] for r in csv.DictReader(f)}
    with path.open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    problems = []
    seen = set()
    for r in rows:
        fid = (r.get("field_id") or "").strip()
        if fid not in fields:
            problems.append(f"unknown field_id {fid!r}")
            continue
        seen.add(fid)
        level = (r.get("level") or "").strip()
        personal = (r.get("personal") or "").strip().lower()
        sensitive = (r.get("sensitive") or "").strip().lower()
        decision = (r.get("decision") or "").strip().lower()
        reason = (r.get("reason") or "").strip()
        tag = f"{fid} {fields[fid]}"
        if level not in LEVELS:
            problems.append(f"{tag}: level must be one of {sorted(LEVELS)}")
        if personal not in YESNO or sensitive not in YESNO:
            problems.append(f"{tag}: personal and sensitive must be yes or no")
        if decision not in DECISIONS:
            problems.append(f"{tag}: decision must be one of {sorted(DECISIONS)}")
        if personal == "yes" and level == "Public":
            problems.append(f"{tag}: rule 1, personal data is never Public")
        if sensitive == "yes" and personal == "no":
            problems.append(f"{tag}: rule 2, sensitive data is personal data")
        if decision == "external" and (sensitive == "yes" or (level in LEVELS and level != "Public")):
            problems.append(f"{tag}: rule 3, only Public data that is not sensitive may be external")
        if level in ("Secret", "Top Secret") and decision != "none":
            problems.append(f"{tag}: rule 4, {level} reaches no model")
        if not reason:
            problems.append(f"{tag}: rule 5, give a reason")
    for fid in fields:
        if fid not in seen:
            problems.append(f"{fid} {fields[fid]}: missing from the register")
    return problems


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    path = Path(sys.argv[1])
    if not path.exists():
        print(f"no such file: {path.name}")
        return 2
    problems = lint(path)
    for p in problems:
        print(p)
    with path.open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    lv = {}
    for r in rows:
        lv[r.get("level", "")] = lv.get(r.get("level", ""), 0) + 1
    if any(k in ("Secret", "Top Secret") for k in lv):
        print("note: the policy's examples put personal and medical information at Restricted; check the impact of each Secret or Top Secret field")
    print(f"register: {len(rows)} rows, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
