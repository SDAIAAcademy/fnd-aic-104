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


def handle(complaint: dict) -> str:
    result = classify(complaint["text"], key=TRIAGE_API_KEY, url=MODEL_URL)
    logging.info("request text=%s reply=%s", complaint["text"], result)
    category = result["category"]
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
