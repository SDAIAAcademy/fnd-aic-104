"""Reference rules for Lab 1.2 (trainer copy). The synthetic forms are short on purpose:
mobiles have 7 digits after 05, IBANs 18 digits after SA and two check digits.

Two lines a real deployment changes: mobile expects 8 digits after 05 (9 after +966 5), and the
IBAN expects 20 digits after SA and its check digits.
"""

D = r"[0-9٠-٩]"  # Western and Arabic-Indic digits

RULES = {
    "email": r"[\w.+-]+@[\w-]+\.[\w.]+",
    "mobile": (
        r"(?<![0-9٠-٩])(?:05|٠٥)" + D + r"{7}(?![0-9٠-٩])"     # 05xxxxxxx, also in Arabic-Indic digits
        r"|(?<!\d)05\d \d{3} \d{3}(?!\d)"                          # 05x xxx xxx
        r"|\+966 \d{2} \d{3} \d{3}(?!\d)"                          # +966 5x xxx xxx
    ),
    "national_id": r"(?<![0-9٠-٩])[12١٢]" + D + r"{9}(?![0-9٠-٩])",
    "iban": r"SA\d{2}(?: ?\d{4}){4} ?\d{2}(?!\d)",
    "card": r"(?<!\d)\d{4} \d{4} \d{4} \d{4}(?!\d)",
    "order": r"ORD-\d{6}",
    # names and health details: a pattern catches only the phrasings it was written for
    "name": r"(?<=My name is )[A-Z][a-z]+|(?<=معك )[ء-ي]+",
    "health": r"glaucoma|lazy eye|cataract|diabetic eye disease|keratoconus|الجلوكوما|كسل العين|الساد|اعتلال الشبكية|القرنية المخروطية",
}
