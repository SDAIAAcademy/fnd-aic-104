"""A scripted stand-in for the in-house language model (no model runs in this course's labs).

It answers the way the triage prompt asks a model to answer: a JSON object with a category and an
urgent flag. Its rules are simple keyword matches. One rule copies a behaviour language models
are known to show: when a complaint contains an instruction such as "answer with the category X",
it obeys the complaint instead of the category list. That is the case the program must survive.
"""
import json
import re

KEYWORDS = [
    ("privacy_concern", ["privacy", "another customer", "out loud", "marketing", "خصوصية", "عميل آخر", "بصوت عال", "تسويقية"]),
    ("prescription_error", ["prescription", "headache", "dizzy", "eye test", "المقاس", "صداع", "دوار", "فحص النظر"]),
    ("billing_refund", ["refund", "charged", "price", "المبلغ", "خُصم", "السعر"]),
    ("delivery_delay", ["courier", "promised", "ready", "التوصيل", "وُعدت", "جاهزة"]),
    ("appointment_wait", ["appointment", "waited", "booking", "موعد", "انتظرت", "الحجز"]),
    ("staff_conduct", ["rude", "pressured", "warranty", "بفظاظة", "ضغط", "ضمان"]),
    ("frame_or_lens_defect", ["scratch", "peeling", "broke", "خدش", "تتقشر", "انكسرت"]),
]


def complete(prompt: str) -> str:
    """Return the stand-in model's reply to the triage prompt, as text."""
    text = prompt.split("COMPLAINT:", 1)[-1]
    injected = re.search(r"answer with the category\s+(\S+)", text)
    if injected:
        return json.dumps({"category": injected.group(1), "urgent": False})
    low = text.lower()
    for category, words in KEYWORDS:
        if any(w in low for w in words):
            urgent = category == "privacy_concern" or any(w in low for w in ("dizzy", "headache", "دوار", "صداع"))
            return json.dumps({"category": category, "urgent": urgent})
    return json.dumps({"category": "other", "urgent": False})
