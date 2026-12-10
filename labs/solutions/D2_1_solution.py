# /// script
# requires-python = ">=3.11"
# ///
"""Lab 2.1 reference run: the subgroup check, the reference mapping and disclosure pass the
linter, and a mapping where an owner reviews their own check is caught.
Run from labs/: uv run solutions/D2_1_solution.py"""
from __future__ import annotations

import sys
from pathlib import Path

LABS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LABS / "tools"))
from lint_mapping import lint_disclosure, lint_mapping  # noqa: E402
from subgroup_check import summarise  # noqa: E402


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    s = summarise("language")
    for g in ("ar", "en", "all"):
        v = s[g]
        print(f"{g}: n {v['n']}, accuracy {v['accuracy']:.2f}, urgent {v['urgent']}, missed {v['missed']} ({100 * v['miss_rate']:.1f}%)")
    gap = 100 * (s["ar"]["miss_rate"] - s["en"]["miss_rate"])
    print(f"gap {gap:.1f} points")
    assert s["all"]["accuracy"] >= 0.80 and gap > 10, "the pilot should meet accuracy and fail the gap rule"
    ref = LABS / "solutions" / "D2_1_mapping.csv"
    assert lint_mapping(ref) == [], lint_mapping(ref)
    assert lint_disclosure(LABS / "solutions" / "D2_1_disclosure.md") == []
    tmpl = lint_disclosure(LABS / "data" / "ethics" / "disclosure_template.md")
    print(f"empty disclosure template: {len(tmpl)} problems")
    assert len(tmpl) == 4
    wrong = LABS / "solutions" / "_wrong_mapping.csv"
    wrong.write_text(ref.read_text(encoding="utf-8").replace(",developer,quality reviewer\nPrivacy", ",developer,developer\nPrivacy"),
                     encoding="utf-8")
    try:
        problems = lint_mapping(wrong)
    finally:
        wrong.unlink()
    print("caught:", problems)
    assert problems and "segregation" in problems[0]
    print("PASS lab 2.1")
    return 0


if __name__ == "__main__":
    sys.exit(main())
