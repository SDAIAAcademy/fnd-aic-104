"""The detector's rules: one regular expression per identifier type. Lab 1.2 edits this file.

Each rule finds text that looks like one kind of personal data. The starter set catches only the
easy forms. Run `uv run tools/detect_pii.py` from labs/ to see which forms it misses.

The course's synthetic identifiers are invalid on purpose: mobiles are one digit short
(05 and 7 digits), IBANs two characters short. A rule for real data would expect 05 and 8
digits, and SA with 22 more characters.
"""

RULES = {
    "email": r"[\w.+-]+@[\w-]+\.[\w.]+",
    "mobile": r"(?<!\d)05\d{7}(?!\d)",
    "national_id": r"(?<!\d)[12]\d{9}(?!\d)",
    # add rules here: iban, card, order, and the other written forms of mobile and national_id
}
