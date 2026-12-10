# /// script
# requires-python = ">=3.11"
# ///
"""Lab 1.3 reference run: the reference register passes the linter; the template and the two
most common mistakes are flagged. Run from labs/: uv run solutions/D1_3_solution.py"""
from __future__ import annotations

import csv
import sys
from pathlib import Path

LABS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LABS / "tools"))
from lint_licences import lint  # noqa: E402


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ref = LABS / "solutions" / "D1_3_licence_register.csv"
    assert lint(ref) == [], lint(ref)
    with ref.open(encoding="utf-8") as f:
        verdicts = {r["asset"]: r["verdict"] for r in csv.DictReader(f)}
    print("verdicts:", verdicts)
    assert verdicts == {"A": "permitted", "B": "blocked", "C": "conditional", "D": "conditional"}
    template = lint(LABS / "data" / "licences" / "licence_register_template.csv")
    print(f"template: {len(template)} problems (expected: every licence is still to be written)")
    assert len(template) == 4
    wrong = LABS / "solutions" / "_wrong_licences.csv"
    text = ref.read_text(encoding="utf-8").replace("B,CC-BY-NC-4.0,yes,blocked", "B,CC-BY-NC-4.0,yes,conditional")
    text = text.replace("D,LicenseRef-Community-Model-Licence-1.0,no,conditional", "D,LicenseRef-Community-Model-Licence-1.0,no,permitted")
    wrong.write_text(text, encoding="utf-8")
    try:
        problems = lint(wrong)
    finally:
        wrong.unlink()
    for p in problems:
        print("  caught:", p)
    assert any(p.startswith("asset B") for p in problems) and any(p.startswith("asset D") for p in problems)
    print("PASS lab 1.3")
    return 0


if __name__ == "__main__":
    sys.exit(main())
