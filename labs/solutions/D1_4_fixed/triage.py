"""Triage a file of complaints: ask the model for a category, file the complaint id in that
category's queue and draft an acknowledgement.

    uv run --with-requirements requirements.txt triage.py sample_complaints.jsonl
"""
import json
import logging
import sys
from pathlib import Path

from jinja2 import Template

from config import MODEL_URL, TRIAGE_API_KEY
from model_client import classify

logging.basicConfig(filename="triage.log", level=logging.INFO, format="%(levelname)s %(message)s")

ACK = Template("Thank you for contacting us about {{ topic }}. A complaints officer will reply within two working days.")

# The model's answer is untrusted input: only these values may become a queue name.
CATEGORIES = {"billing_refund", "prescription_error", "frame_or_lens_defect", "appointment_wait",
              "staff_conduct", "delivery_delay", "privacy_concern"}


def handle(complaint: dict) -> str:
    try:
        result = classify(complaint["text"], key=TRIAGE_API_KEY, url=MODEL_URL)
        category = result.get("category") if isinstance(result, dict) else None
    except (ValueError, RuntimeError):
        category = None
    if category not in CATEGORIES:
        logging.warning("complaint %s: answer outside the category list, sent to human review", complaint["complaint_id"])
        category = "human_review"
    # ids and categories only: the complaint text and the reply stay out of the log
    logging.info("complaint %s -> %s", complaint["complaint_id"], category)
    queue = Path("queues") / f"{category}.txt"
    queue.parent.mkdir(exist_ok=True)
    with open(queue, "a", encoding="utf-8") as f:
        f.write(complaint["complaint_id"] + "\n")
    return ACK.render(topic=category.replace("_", " "))


def main() -> None:
    path = Path(sys.argv[1] if len(sys.argv) > 1 else "sample_complaints.jsonl")
    with path.open(encoding="utf-8") as f:
        for line in f:
            handle(json.loads(line))
    print("triaged", path.name)


if __name__ == "__main__":
    main()
