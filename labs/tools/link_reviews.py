# /// script
# requires-python = ">=3.11"
# ///
"""Link the masked export to the public review posts and count the people re-identified.

    uv run tools/link_reviews.py                          # join on branch, visit_date, product
    uv run tools/link_reviews.py --keys branch,visit_date
    uv run tools/link_reviews.py --month                  # coarsen the visit date to its month first

A masked row is re-identified when exactly one review post shares all the join keys with it and
no other masked row shares them too: that post's first name now sits beside the complaint, the
birth year and the category. The script prints counts and three examples by pseudonym.
"""
from __future__ import annotations

import argparse
import csv
import sys
from collections import defaultdict
from pathlib import Path

LABS = Path(__file__).resolve().parents[1]


def read(name: str) -> list[dict]:
    with (LABS / "data" / name).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def link(keys: list[str], month: bool = False) -> tuple[int, int, list[tuple[dict, dict]]]:
    masked, posts = read("masked_export.csv"), read("public_reviews.csv")

    def key(r: dict) -> tuple:
        vals = []
        for k in keys:
            v = r[k]
            if month and k == "visit_date":
                v = v[:7]
            vals.append(v)
        return tuple(vals)

    by_post, by_masked = defaultdict(list), defaultdict(list)
    for p in posts:
        by_post[key(p)].append(p)
    for m in masked:
        by_masked[key(m)].append(m)
    candidates = sum(1 for m in masked if by_post.get(key(m)))
    unique = [(m, by_post[key(m)][0]) for m in masked if len(by_post.get(key(m), [])) == 1 and len(by_masked[key(m)]) == 1]
    return len(masked), candidates, unique


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--keys", default="branch,visit_date,product")
    ap.add_argument("--month", action="store_true")
    a = ap.parse_args()
    keys = [k.strip() for k in a.keys.split(",") if k.strip()]
    allowed = {"branch", "visit_date", "product"}
    if not keys or set(keys) - allowed:
        print(f"keys must be among {sorted(allowed)}")
        return 1
    n, cand, unique = link(keys, a.month)
    print(f"join keys: {', '.join(keys)}{' (visit date as month)' if a.month else ''}")
    print(f"masked rows: {n}")
    print(f"rows with at least one matching post: {cand}")
    print(f"rows re-identified (one post, one row): {len(unique)}")
    for m, p in unique[:3]:
        print(f"  {m['pseudonym']}: born {m['birth_year']}, {m['category']} -> the post signed '{p['name']}'")
    return 0


if __name__ == "__main__":
    sys.exit(main())
