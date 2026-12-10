# /// script
# requires-python = ">=3.11"
# ///
"""The numbers of the parallel examples on the slides and in the bank, computed here.

    uv run _tools/slide_numbers.py

The HR leave assistant of the Day 2 slide "subgroup-gap" is an invented example with invented
counts; Hamhim's own pilot numbers come from tools/subgroup_check.py in Lab 2.1.
"""
from __future__ import annotations


def share(missed: int, urgent: int) -> float:
    return 100 * missed / urgent


def main() -> None:
    # Day 2, subgroup-gap: urgent leave requests missed, by language of the request
    groups = {"Arabic": (6, 40), "English": (2, 50)}
    shares = {g: share(m, u) for g, (m, u) in groups.items()}
    for g, (m, u) in groups.items():
        print(f"subgroup-gap  {g:8s} missed {m} of {u} urgent = {shares[g]:.1f}%")
    gap = shares["Arabic"] - shares["English"]
    print(f"subgroup-gap  gap {gap:.1f} points; limit 10; {'blocked' if gap > 10 else 'within the limit'}")
    # Bank, q-recall-01: 18 of 24 labelled mobiles found, 3 false alarms
    found, labelled, false_alarms = 18, 24, 3
    print(f"q-recall-01   recall {found / labelled:.2f}; precision {found / (found + false_alarms):.2f}; "
          f"missed share {(labelled - found) / labelled:.2f}; hits minus false alarms {(found - false_alarms) / labelled:.2f}")


if __name__ == "__main__":
    main()
