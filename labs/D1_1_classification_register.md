---
course: "Responsible Data and AI Practice for Builders"
code: "FND-AIC-104"
version: "2027.1.0"
lab: "1.1"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fnd-aic-104/labs/D1_1_classification_register.html"
---

# Lab 1.1 · A classification register

Annotate the assistant's brief principle by principle, then classify 24 fields of a synthetic inventory and give each a handling decision, without AI help

Day 1 · Session 1: Data protection principles and classification

### Goal

Before anyone writes the triage assistant, decide what each piece of its data is, how sensitive it is and which model, if any, may see it. You leave with an annotated brief and a classification register for 24 fields.

> **AI-off.** Do this lab without an AI assistant, as the catalog entry asks: the supervised check asks for the same judgements on paper.

## What you need

- `data/brief.md`: the build brief, ten numbered lines
- `data/handling_rules.md`: Hamhim's four levels, three decisions and five rules
- `data/inventory.csv`: the 24 fields; `data/register_template.csv`: the register to fill
- A terminal in `labs/` with uv (the setup check passed)

### Annotate the brief: mark the data protection principle each line touches 10 min

For each of the ten lines of `brief.md`, write the data protection principle it touches and what the build must change. Use the principles of the session: lawful basis, purpose, minimisation, retention, transfer, security, breach notice, transparency, the rights of the person.

| Line | Principle | What the build must change |
| --- | --- | --- |
| 1 |  |  |
| 2 to 10 |  |  |

### Classify the 24 fields: level, personal, sensitive 18 min

Copy `data/register_template.csv` to `my_register.csv`. For each field fill `level` (Public, Restricted, Secret, Top Secret), `personal` and `sensitive` (yes or no). Ask of each field: what harm would its disclosure do, and to whom?

### Give each field a handling decision: external service, in-house model or no model 12 min

Fill `decision`: `external`, `in-house` or `none`, and a short `reason`. A field the triage does not need is `none`, whatever its level: that is minimisation.

### Run the register linter and fix every rule it flags 10 min

The linter checks Hamhim's five rules and that nothing is missing. It cannot know a field's right level: a register can pass and still be wrong.

```
uv run tools/lint_register.py my_register.csv
```

### Compare with a neighbour and write down why you differ on three fields 10 min

Find the three fields where your registers differ most. For each, write two lines: your reason, their reason, and which one the policy's impact levels support.

### ✱ Stretch

Classify the whole prompt the assistant would send for one complaint: the category list, the complaint text, the branch and the visit date together. Which level does the combined set take, and why?

## Check yourself

1. Which fields can never be `external`, whatever the task needs?
2. Why can a field be Restricted and still be `in-house`, while another Restricted field is `none`?
3. Which line of the brief would change the lawful basis the build relies on?
