---
course: "Responsible Data and AI Practice for Builders"
code: "FND-AIC-104"
version: "2027.1.0"
lab: "1.2"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fnd-aic-104/labs/D1_2_detection_reidentification.html"
---

# Lab 1.2 · Detection and a re-identification attempt

Improve a rule-based detector on 60 labelled complaints, then link a masked export to public review posts

Day 1 · Session 2: Personal data in text and the limits of masking

### Goal

Measure what a rule-based detector finds in complaint text and what it misses, then try to put names back on a masked export using posts anyone can read. You leave with a recall table, a linkage count and a decision on what the masked text may be classified as.

> **AI-tutor for the regular expressions.** An assistant may explain a pattern you wrote. Do not paste complaint text or rows of the export into it: treat the synthetic data as if it were real.

## What you need

- `data/complaints.jsonl` (400 complaints) and `data/complaints_labels.csv` (the identifiers, names and health details planted in the first 60)
- `tools/pii_rules.py`: the rules you edit; `tools/detect_pii.py`: the evaluation
- `data/masked_export.csv` and `data/public_reviews.csv`; `tools/link_reviews.py`

### Run the starter detector and read its recall per type 8 min

```
uv run tools/detect_pii.py --show-misses
```

Recall is the share of the labelled items a rule found. Read the misses: which written forms of a mobile number does the starter rule not expect?

### Add rules for the identifier types it misses and measure again 17 min

Edit `tools/pii_rules.py`: add `iban`, `card` and `order`, and widen `mobile` and `national_id` for spaces, the international form and Arabic-Indic digits. Re-run after each rule. The synthetic numbers are short on purpose; the file says how.

| Type | Recall before | Recall after |
| --- | --- | --- |
| mobile |  |  |
| national_id |  |  |
| iban, card, order |  |  |

### List the misses no rule can catch: names and health details 8 min

Try one rule for names and one for health details. Read what they still miss and write down the three kinds of personal data your rules will never find reliably.

### Link the masked export to the review posts 17 min

The export has no names, IDs or numbers, only a pseudonym per row. The review posts are public and signed with a first name.

```
uv run tools/link_reviews.py
uv run tools/link_reviews.py --keys branch,visit_date
```

How many masked rows get exactly one name? What else does each re-identified row now reveal about that person?

### Decide what the masked text may be classified as 10 min

Write two sentences: may the masked export be classified Public and go to the external service? Use your recall table and your linkage count as the evidence.

### ✱ Stretch

Coarsen the visit date to its month (`--month`) and count how many links survive. Is that enough to change your decision?

## Check yourself

1. Why does a recall of 1.00 on identifiers not make the masked text safe?
2. Which columns of the export did the linkage use, and which of them does triage need?
3. Is a pseudonymised row personal data? Which national guideline says so?
