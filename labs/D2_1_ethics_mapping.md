---
course: "Responsible Data and AI Practice for Builders"
code: "FND-AIC-104"
version: "2027.1.0"
lab: "2.1"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fnd-aic-104/labs/D2_1_ethics_mapping.html"
---

# Lab 2.1 · Ethics mapping and disclosure

Map the seven principles to checks, measure the pilot's subgroup gap and draft the user disclosure

Day 2 · Session 1: Ethics principles as build checks

### Goal

Turn the seven AI ethics principles into checks the triage build must pass, each with its evidence, an owner and a reviewer who is not the owner, and write the disclosure a customer will read. You leave with a mapping table and a disclosure statement.

> **AI-full for the disclosure draft.** An assistant may draft it. You check every sentence against your build pack: a sentence the pack does not support is removed or the pack is changed.

## What you need

- `data/ethics/project_plan.md` and `data/ethics/pilot_log.csv` (a synthetic pilot of 400 complaints)
- `data/ethics/mapping_template.csv` and `data/ethics/disclosure_template.md`
- `tools/subgroup_check.py` and `tools/lint_mapping.py`
- Your registers from Day 1, or the reference ones the trainer shares

### Read the project plan and choose the risk tier with one reason 8 min

Which of the four tiers of the AI Ethics Principles fits the assistant as planned? Write the tier and the one fact of the plan that decides it.

### Map the seven principles to a build check, its evidence and an owner 18 min

Copy the template to `my_mapping.csv`. For each principle: what could go wrong in this build, the check that would catch it, and the evidence the check leaves behind. A check is something that can fail.

### Run the subgroup check on the pilot log and record the gap 10 min

```
uv run tools/subgroup_check.py
```

Compare the result with the acceptance rule in the plan. Write what the release decision must be and why.

### Name a reviewer for each check who is not its owner 6 min

Use the roles in the plan. The person who builds a check does not sign it off.

```
uv run tools/lint_mapping.py my_mapping.csv
```

### Draft the user disclosure and check every sentence against the pack 18 min

Copy the template to `my_disclosure.md` and write for a customer, in at most 150 words. Then mark each sentence with the line of your pack that makes it true.

```
uv run tools/lint_mapping.py my_mapping.csv --disclosure my_disclosure.md
```

### ✱ Stretch

Write the disclosure in Arabic as well and compare: what did you have to say differently, and is the Arabic one as easy to read?

## Check yourself

1. Which principle's check does the pilot fail, and who decides what happens next?
2. Which sentence of your disclosure would become false if the team kept every draft to train a model?
3. What in the plan would move the assistant to a higher tier?
