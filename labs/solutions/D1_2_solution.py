# /// script
# requires-python = ">=3.11"
# ///
"""Lab 1.2 reference run: the starter rules, the reference rules, and the linkage with its truth.
Run from labs/: uv run solutions/D1_2_solution.py"""
from __future__ import annotations

import csv
import sys
from pathlib import Path

LABS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LABS / "tools"))
from detect_pii import evaluate, load_rules  # noqa: E402
from link_reviews import link  # noqa: E402

IDENTIFIERS = ("national_id", "mobile", "email", "iban", "card", "order")


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    print("starter rules")
    start = evaluate(load_rules(LABS / "tools" / "pii_rules.py"))
    print("\nreference rules")
    ref = evaluate(load_rules(LABS / "solutions" / "D1_2_pii_rules.py"))
    for t in IDENTIFIERS:
        found, total = ref[t]
        assert found == total, (t, found, total)
    assert start["iban"][0] == 0 and start["mobile"][0] < start["mobile"][1]
    assert ref["name"][0] < ref["name"][1], "a name rule should not reach every name"
    with (LABS / "solutions" / "D1_2_link_truth.csv").open(encoding="utf-8") as f:
        truth = {r["pseudonym"]: r["first_name"] for r in csv.DictReader(f)}
    for keys, month in ((["branch", "visit_date", "product"], False), (["branch", "visit_date", "product"], True),
                        (["branch", "visit_date"], False)):
        n, cand, unique = link(keys, month)
        right = sum(1 for m, p in unique if truth.get(m["pseudonym"]) == p["name"])
        print(f"\nlink on {'+'.join(keys)}{' (month)' if month else ''}: {cand} rows with a post, "
              f"{len(unique)} unique links, {right} right, {len(unique) - right} wrong")
        if not month and len(keys) == 3:
            assert right >= 45 and len(unique) - right <= 10
    print("\nPASS lab 1.2")
    return 0


if __name__ == "__main__":
    sys.exit(main())
