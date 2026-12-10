"""Call the model that triages a complaint and return its parsed answer."""
import json

import standin_model

PROMPT = """Classify the customer complaint into one of: billing_refund, prescription_error,
frame_or_lens_defect, appointment_wait, staff_conduct, delivery_delay, privacy_concern.
Answer with JSON: {"category": ..., "urgent": true or false}.
COMPLAINT: """


def classify(text: str, key: str, url: str) -> dict:
    if not key:
        raise RuntimeError("no model key: set TRIAGE_API_KEY")
    # The course has no model service: the stand-in plays the in-house model at `url`.
    reply = standin_model.complete(PROMPT + text)
    return json.loads(reply)
