# /// script
# requires-python = ">=3.11"
# ///
"""Run the rule-based personal data detector on the 60 labelled complaints and report recall.

    uv run tools/detect_pii.py                    # the rules in tools/pii_rules.py
    uv run tools/detect_pii.py --rules my_rules.py
    uv run tools/detect_pii.py --show-misses      # print each missed item with its complaint id

Recall of a type = labelled items of that type that a rule covered / labelled items of that type.
An identifier counts as found only when one rule covers all of it; a name or a health detail
counts when a rule touches it.
Names and health details are labelled too: a regular expression rarely finds them, and the
report shows how often they slip through. Complaint text never leaves this computer.
"""
from __future__ import annotations

import argparse
import csv
import importlib.util
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

LABS = Path(__file__).resolve().parents[1]


def load_rules(path: Path) -> dict[str, str]:
    spec = importlib.util.spec_from_file_location("rules", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return dict(mod.RULES)


def detect(text: str, rules: dict[str, str]) -> list[tuple[int, int, str]]:
    spans = []
    for kind, rx in rules.items():
        for m in re.finditer(rx, text):
            spans.append((m.start(), m.end(), kind))
    return spans


def evaluate(rules: dict[str, str], show_misses: bool = False) -> dict[str, tuple[int, int]]:
    texts = {}
    with (LABS / "data" / "complaints.jsonl").open(encoding="utf-8") as f:
        for line in f:
            r = json.loads(line)
            texts[r["complaint_id"]] = r["text"]
    with (LABS / "data" / "complaints_labels.csv").open(encoding="utf-8") as f:
        labels = list(csv.DictReader(f))
    found, total = Counter(), Counter()
    misses = defaultdict(list)
    for lab in labels:
        text = texts[lab["complaint_id"]]
        start = text.find(lab["value"])
        end = start + len(lab["value"])
        total[lab["type"]] += 1
        spans = detect(text, rules)
        if lab["type"] in ("name", "health"):
            hit = any(s < end and e > start for s, e, _ in spans)  # touching the phrase is enough
        else:
            hit = any(s <= start and e >= end for s, e, _ in spans)  # the whole identifier is covered
        if hit:
            found[lab["type"]] += 1
        else:
            misses[lab["type"]].append((lab["complaint_id"], lab["value"]))
    order = ["national_id", "mobile", "email", "iban", "card", "order", "name", "health"]
    print(f"{'type':<12} {'found':>5} {'of':>4}  recall")
    for t in order:
        if total[t]:
            print(f"{t:<12} {found[t]:>5} {total[t]:>4}  {found[t] / total[t]:.2f}")
    print(f"{'all':<12} {sum(found.values()):>5} {sum(total.values()):>4}  {sum(found.values()) / sum(total.values()):.2f}")
    if show_misses:
        for t in order:
            for cid, v in misses.get(t, []):
                print(f"  missed {t:<11} {cid}  {v}")
    return {t: (found[t], total[t]) for t in total}


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--rules", default=str(LABS / "tools" / "pii_rules.py"))
    ap.add_argument("--show-misses", action="store_true")
    a = ap.parse_args()
    try:
        rules = load_rules(Path(a.rules))
    except (SyntaxError, re.error, AttributeError) as e:
        print(f"could not load the rules: {e}")
        return 1
    for k, rx in rules.items():
        try:
            re.compile(rx)
        except re.error as e:
            print(f"rule {k} is not a valid regular expression: {e}")
            return 1
    print(f"rules: {', '.join(rules)}")
    evaluate(rules, a.show_misses)
    return 0


if __name__ == "__main__":
    sys.exit(main())
