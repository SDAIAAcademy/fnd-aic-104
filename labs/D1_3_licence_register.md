---
course: "Responsible Data and AI Practice for Builders"
code: "FND-AIC-104"
version: "2027.1.0"
lab: "1.3"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fnd-aic-104/labs/D1_3_licence_register.html"
---

# Lab 1.3 · A licence register

Judge two models and two datasets against Hamhim's stated use and write each condition as an action

Day 1 · Session 3: Licences and provenance

### Goal

Judge two models and two datasets against what Hamhim wants to do with them, and turn every condition into an action someone owns. You leave with a licence register: each asset permitted, conditional or blocked.

> **AI-tutor.** An assistant may explain a licence clause. The verdict and its reason are yours: the review asks you to defend them.

## What you need

- `data/licences/use.md`: the stated use, the four assets and what Hamhim plans for each
- The four cards in `data/licences/`, and `community_model_licence.md` (an invented licence written for the course)
- The SPDX licence list: [spdx.org/licenses](https://spdx.org/licenses/)
- The register template in `data/licences/` and `tools/lint_licences.py`

### Read the use description and the four asset cards 10 min

For each asset, write in one line what Hamhim will do with it: run it, train with it, change it, share it with another company.

### Look up each licence identifier in the SPDX licence list 8 min

Find each identifier on the SPDX list and open its text. A licence that is not on the list is written `LicenseRef-` and a name: read that one in full.

### Mark each asset permitted, conditional or blocked against the stated use 17 min

Copy `licence_register_template.csv` to `my_licence_register.csv` and fill `licence_id`, `on_spdx_list`, `verdict` and `conditions`. Permitted: the planned use is allowed with routine notices. Conditional: allowed only if something is done. Blocked: the planned use is not allowed.

### Write each condition as an action with an owner 15 min

"Give attribution" is not an action. "Ship a notice file with the creator's citation line and the licence link" is. Name the role that does it as `owner`, and a different role that checks it was done as `reviewer`.

### Run the register linter and settle what it flags 10 min

```
uv run tools/lint_licences.py my_licence_register.csv
```

### ✱ Stretch

Read `service_terms_excerpt.md`. Who holds the rights in a reply the assistant drafts and an officer edits? What does clause 9 do to the classification register?

## Check yourself

1. Which plan in `use.md` does a clause of asset D's licence stop, and which line of the brief made the same plan?
2. Why is the dataset under a NonCommercial licence blocked even though Hamhim would not sell it?
3. What changes for asset C if Hamhim stops sharing the triage component with its partner?
