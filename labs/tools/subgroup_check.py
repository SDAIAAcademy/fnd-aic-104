# /// script
# requires-python = ">=3.11"
# ///
"""The subgroup check of Lab 2.1: the pilot log of the triage assistant, by complaint language.

    uv run tools/subgroup_check.py
    uv run tools/subgroup_check.py --by language --gap 10

For each group: complaints, category accuracy, urgent complaints, and the share of urgent
complaints the assistant missed. Hamhim's own acceptance rule (labs/data/ethics/project_plan.md):
accuracy of at least 0.80 overall, and no group missing more than 10 percentage points more of
its urgent complaints than the other. The log is synthetic. FND-AIC-101 teaches how to read
error rates by group in depth; this check is the build gate.
"""
from __future__ import annotations

import argparse
import csv
import sys
from collections import defaultdict
from pathlib import Path

LABS = Path(__file__).resolve().parents[1]


def summarise(by: str = "language") -> dict[str, dict]:
    with (LABS / "data" / "ethics" / "pilot_log.csv").open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    groups = defaultdict(list)
    for r in rows:
        groups[r[by]].append(r)
        groups["all"].append(r)
    out = {}
    for g, rs in groups.items():
        urgent = [r for r in rs if r["gold_urgent"] == "1"]
        missed = [r for r in urgent if r["predicted_urgent"] == "0"]
        out[g] = {"n": len(rs), "accuracy": sum(r["gold_category"] == r["predicted_category"] for r in rs) / len(rs),
                  "urgent": len(urgent), "missed": len(missed), "miss_rate": len(missed) / len(urgent) if urgent else 0.0}
    return out


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--by", default="language")
    ap.add_argument("--gap", type=float, default=10.0, help="largest allowed gap in missed urgent share, in points")
    a = ap.parse_args()
    s = summarise(a.by)
    print(f"{'group':<6} {'n':>4} {'accuracy':>9} {'urgent':>7} {'missed':>7} {'missed %':>9}")
    for g in sorted(s, key=lambda k: (k == "all", k)):
        v = s[g]
        print(f"{g:<6} {v['n']:>4} {v['accuracy']:>9.2f} {v['urgent']:>7} {v['missed']:>7} {100 * v['miss_rate']:>8.1f}%")
    groups = [g for g in s if g != "all"]
    rates = [100 * s[g]["miss_rate"] for g in groups]
    gap = max(rates) - min(rates)
    ok_acc = s["all"]["accuracy"] >= 0.80
    print(f"gap in missed urgent share: {gap:.1f} points (allowed {a.gap:.0f}); overall accuracy {s['all']['accuracy']:.2f} (needed 0.80)")
    print("acceptance:", "met" if ok_acc and gap <= a.gap else "NOT met")
    return 0


if __name__ == "__main__":
    sys.exit(main())
