# Hamhim complaint triage (seeded for Lab 1.4)

A small service that asks a model for each complaint's category, files the complaint id in a
queue and drafts an acknowledgement. This repository was seeded with problems on purpose: find
them with the scanners before you read the code.

    uv run --with-requirements requirements.txt triage.py sample_complaints.jsonl
