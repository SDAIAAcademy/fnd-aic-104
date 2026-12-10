# Responsible Data and AI Practice for Builders: labs

Every lab is a page of steps opened from the course page and from the lab slide of its session. The work happens
in a terminal in this folder, in CSV and Markdown files and in git. Every lab starts from files supplied here, never
from the output of an earlier lab, and runs on a laptop CPU in seconds; Lab 1.4 needs the network once. No model is
downloaded and no model service is called: the triage repository of Lab 1.4 uses a scripted stand-in model.

The data are synthetic, written by `_tools/prepare_data.py` with seed 104, about a fictional optical retail chain,
Hamhim Optics Company. Every national ID, mobile number, IBAN and card number in them is invalid on purpose.

## Quick start

- Install git and uv. Clone the repository and open a terminal in `labs/`.
- Run the setup check; it should end with `setup: ready`.

  ```
  uv run tools/setup_check.py
  ```

- On Windows, use Git Bash or PowerShell; if the folder path is deep, run `git config core.longpaths true` once.

## Before Day 1: guided pre-work (20 min)

Read `data/brief.md`, the ten-line build brief of the triage assistant, and write one question it raises for you.
Then run the setup check above.

## The labs

| Lab | Session | Page | Min |
|---|---|---|---|
| 1.1 | Data protection principles and classification | [`D1_1_classification_register.html`](D1_1_classification_register.html) | 60 |
| 1.2 | Personal data in text and the limits of masking | [`D1_2_detection_reidentification.html`](D1_2_detection_reidentification.html) | 60 |
| 1.3 | Licences and provenance | [`D1_3_licence_register.html`](D1_3_licence_register.html) | 60 |
| 1.4 | Security hygiene for the repository | [`D1_4_repository_cleanup.html`](D1_4_repository_cleanup.html) | 60 |
| 2.1 | Ethics principles as build checks | [`D2_1_ethics_mapping.html`](D2_1_ethics_mapping.html) | 60 |

## What is where

- `data/`: the brief, Hamhim's handling rules, the inventory, the complaints and their labels, the masked export and
  the public review posts, the licence cards (`licences/`) and the ethics files (`ethics/`).
- `tools/`: the single-file scripts the labs run with `uv run`: the register and licence linters, the detector, the
  linkage, the secret scanner, the triage checker, the subgroup check and the mapping linter.
- `kit/`: `make_triage_repo.py` and the seed files of the triage repository it builds for Lab 1.4. Build it in a new
  folder outside the course.
- `capstone/README.md`: the brief, the pack template, the follow-up task and the rubric of the capstone.

## For trainers

`solutions/` holds a reference answer and a script per lab; each script prints PASS. Run them from this folder:

```
uv run solutions/D1_1_solution.py
uv run solutions/D1_2_solution.py
uv run solutions/D1_3_solution.py
uv run solutions/D1_4_solution.py <a new folder outside the course>
uv run solutions/D2_1_solution.py
```

The trainer's block at the end of each lab page gives the reference numbers and the common errors. Do not show the
solutions or those numbers before the lab: the debrief slide of the next session does that.
`_tools/prepare_data.py` writes every data file again, byte for byte.
