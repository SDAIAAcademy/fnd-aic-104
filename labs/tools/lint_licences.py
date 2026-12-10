# /// script
# requires-python = ">=3.11"
# ///
"""Check a licence register (labs/data/licences/licence_register_template.csv) for completeness
and for the mistakes a licence review most often makes.

    uv run tools/lint_licences.py my_licence_register.csv

The list below holds a few identifiers from the SPDX licence list (version 3.29.0 was current
when the course was written); look any other identifier up at https://spdx.org/licenses/.
A licence that is not on the list is written LicenseRef- followed by a name.
"""
from __future__ import annotations

import csv
import sys
from pathlib import Path

SPDX_SAMPLE = {"Apache-2.0", "MIT", "BSD-3-Clause", "CC0-1.0", "CC-BY-4.0", "CC-BY-SA-4.0", "CC-BY-NC-4.0",
               "CC-BY-NC-SA-4.0", "CC-BY-ND-4.0", "GPL-3.0-only", "ODbL-1.0"}
VERDICTS = {"permitted", "conditional", "blocked"}


def lint(path: Path) -> list[str]:
    with path.open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    problems = []
    assets = {(r.get("asset") or "").strip() for r in rows}
    for a in "ABCD":
        if a not in assets:
            problems.append(f"asset {a}: missing")
    for r in rows:
        a = (r.get("asset") or "").strip()
        lid = (r.get("licence_id") or "").strip()
        on = (r.get("on_spdx_list") or "").strip().lower()
        verdict = (r.get("verdict") or "").strip().lower()
        action = (r.get("action") or "").strip()
        owner = (r.get("owner") or "").strip()
        reviewer = (r.get("reviewer") or "").strip()
        if not lid:
            problems.append(f"asset {a}: write the licence identifier from the card")
            continue
        if lid.startswith("LicenseRef-"):
            if on != "no":
                problems.append(f"asset {a}: a LicenseRef- identifier is not on the SPDX list")
            if verdict == "permitted":
                problems.append(f"asset {a}: a custom licence: read every clause against the stated use before calling it permitted")
        elif lid in SPDX_SAMPLE:
            if on != "yes":
                problems.append(f"asset {a}: {lid} is on the SPDX list")
        else:
            problems.append(f"asset {a}: {lid} is not a known identifier; check https://spdx.org/licenses/")
        if verdict not in VERDICTS:
            problems.append(f"asset {a}: verdict must be one of {sorted(VERDICTS)}")
        if "-NC" in lid and verdict != "blocked":
            problems.append(f"asset {a}: Hamhim is a for-profit company and its use is commercial; a NonCommercial licence does not cover it")
        if verdict in ("conditional", "blocked") and (not action or not owner):
            problems.append(f"asset {a}: a {verdict} asset needs an action and an owner")
        if verdict in ("conditional", "blocked") and (not reviewer or reviewer.lower() == owner.lower()):
            problems.append(f"asset {a}: name a reviewer who is not the owner")
        if lid.startswith("CC-BY") and verdict == "permitted":
            problems.append(f"asset {a}: a CC BY licence attaches conditions when the material is shared; check the stated use")
    return problems


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) != 2 or not Path(sys.argv[1]).exists():
        print(__doc__)
        return 2
    problems = lint(Path(sys.argv[1]))
    for p in problems:
        print(p)
    print(f"licence register: {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
