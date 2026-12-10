---
course: "Responsible Data and AI Practice for Builders"
code: "FND-AIC-104"
version: "2027.1.0"
lab: "1.4"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fnd-aic-104/labs/D1_4_repository_cleanup.html"
---

# Lab 1.4 · Repository clean-up

Build the seeded triage repository, scan it, fix its secrets, dependencies, output handling and logs, and show the fixes in its history

Day 1 · Session 4: Security hygiene for the repository

### Goal

Take over a triage repository that was built in a hurry. Find its secrets, its loose dependencies, the place where it trusts the model too much and the log that keeps complaint text; fix them in commits a reviewer can read. You leave with scan reports before and after.

> **AI-tutor for scan output.** The scanner prints four characters of each secret and a fingerprint, never the value, so its report can be shown to an assistant. Never paste the files themselves.

## What you need

- A terminal in `labs/`, git and uv; the network once, for the dependency audit
- `kit/make_triage_repo.py`: builds the seeded repository in a new folder outside the course
- `tools/scan_secrets.py` (secrets in files and history), `tools/check_triage_repo.py` (eight checks of the fixes); the audit runs `pip-audit` through `uvx`

### Build the seeded repository, run both scans and save the before reports 10 min

```
uv run kit/make_triage_repo.py ../../hamhim-triage
uv run tools/scan_secrets.py ../../hamhim-triage --report before_secrets.txt
cd ../../hamhim-triage
uvx pip-audit -r requirements.txt > before_audit.txt
cd -
```

The three commits are the same for everyone. Read the reports before the code: what kind of secret, in which file, in which commit?

### Move the two secrets out of the code into the environment and record the rotation 12 min

Read both values from the environment in `config.py`. Stop tracking `.env` (`git rm --cached .env`), ignore it, and add a `.env.example` with empty values. The secrets stay in the history: write `ROTATION.md` with each fingerprint, who replaces the secret at its source and who checks it.

### Pin every dependency and audit again 12 min

Which requirement does the code not use? Remove it. Pin the rest with `==`, including what they pull in (`uv pip compile` writes the full list), then run the audit again.

### Check the model's category against an allow-list and stop logging complaint text 16 min

Complaint `C-9001` carries an instruction, and the stand-in model obeys it, as language models can. Make the program accept only the seven categories and send anything else to a `human_review` queue. Log the complaint id and the category, nothing else.

### Run the scans again, commit the fixes and save the after reports 10 min

```
uv run tools/check_triage_repo.py ../../hamhim-triage
uv run tools/scan_secrets.py ../../hamhim-triage --report after_secrets.txt
cd ../../hamhim-triage
uvx pip-audit -r requirements.txt > after_audit.txt
cd -
```

One commit per fix, each with a message that says what changed and why.

### ✱ Stretch

Make the scanner a pre-commit hook in the triage repository and show it stopping a commit that adds a key.

## Check yourself

1. Why is deleting the key from `config.py` not enough?
2. Which advisory ids disappeared between your two audits, and why did one package disappear altogether?
3. What reaches the queue folder now when the model's answer is not a category?
