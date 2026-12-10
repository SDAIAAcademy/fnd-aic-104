# /// script
# requires-python = ">=3.11"
# ///
"""Lab 1.1 reference run: the reference register passes the linter, agrees with the key, and a
register with the three most common errors is caught. Run from labs/: uv run solutions/D1_1_solution.py"""
from __future__ import annotations

import csv
import io
import sys
from pathlib import Path

LABS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LABS / "tools"))
from lint_register import lint  # noqa: E402


def rows(p: Path) -> dict[str, dict]:
    with p.open(encoding="utf-8") as f:
        return {r["field_id"]: r for r in csv.DictReader(f)}


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ref = LABS / "solutions" / "D1_1_register.csv"
    assert lint(ref) == [], lint(ref)
    key = rows(LABS / "solutions" / "D1_1_register_key.csv")
    mine = rows(ref)
    for fid, k in key.items():
        for col in ("level", "personal", "sensitive", "decision"):
            assert mine[fid][col] == k[col], (fid, col, mine[fid][col], k[col])
    highest = [fid for fid, k in key.items() if k["highest"] == "yes"]
    print("highest-sensitivity fields:", ", ".join(f"{f} {mine[f]['field']}" for f in highest))
    # the errors a room makes: health data sent out, a published list called personal, no reason
    wrong = LABS / "solutions" / "_wrong_register.csv"
    text = ref.read_text(encoding="utf-8")
    text = text.replace("F09,prescription,Restricted,yes,yes,none", "F09,prescription,Public,no,no,external")
    text = text.replace("F15,category_list,Public,no,no,external,", "F15,category_list,Public,yes,no,external,")
    text = text.replace("F24,network_diagram,Restricted,no,no,none,Design of security systems (Restricted in the policy's examples); no model needs it",
                        "F24,network_diagram,Restricted,no,no,none,")
    wrong.write_text(text, encoding="utf-8")
    try:
        problems = lint(wrong)
    finally:
        wrong.unlink()
    for p in problems:
        print("  caught:", p)
    assert any(p.startswith("F15") and "rule 1" in p for p in problems)
    assert any(p.startswith("F24") and "rule 5" in p for p in problems)
    # F09 as Public/not personal/external passes rules 1 to 4: only the key or a neighbour catches it
    assert not any(p.startswith("F09") for p in problems)
    counts = {}
    for r in mine.values():
        counts[r["decision"]] = counts.get(r["decision"], 0) + 1
    print("decisions:", counts)
    assert counts == {"in-house": 6, "none": 14, "external": 4}, counts
    print("PASS lab 1.1")
    return 0


if __name__ == "__main__":
    sys.exit(main())
