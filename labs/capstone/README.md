# Capstone: a responsible build pack and its review

## The brief

Hamhim Optics Company wants to start writing its complaint-triage assistant. Before it does, the head of the build
team asks for one pack that shows the build is responsible: what its data are and where each field may go, what
masking does and does not hide, which models and datasets it may use and on what conditions, a repository a
reviewer can trust, and the checks and the disclosure that turn the ethics principles into work.

You may use your own project instead of Hamhim's, with synthetic data only: no real person's data, no real secret,
no file your organisation has not released.

## The follow-up task (40 min, after Day 2)

Most of the pack is the work of the five labs. Assemble it in a public GitHub repository of your own, fill the gaps
the debriefs showed, and write `PACK.md` with one paragraph per part. Hamhim's synthetic files may be published;
check that nothing else is in the repository with the secret scanner before you push.

## The pack

```
PACK.md                       one paragraph per part below, and the three decisions you are proudest of
1_register/brief_annotated.md the ten lines of the brief, each with its principle and what the build changes
1_register/register.csv       24 fields: level, personal, sensitive, decision, reason
2_detection/recall.md         recall per type, before and after your rules, and the misses no rule catches
2_detection/linkage.md        the linkage counts and the decision on what the masked text may be classified as
3_licences/register.csv       each asset permitted, conditional or blocked, each condition an action with an owner
4_repository/                 the cleaned triage repository with its own history, or a link to it
4_repository/reports/         the scan and audit reports, before and after
5_ethics/mapping.csv          risk tier and reason; seven principles, each with a check, evidence, owner, reviewer
5_ethics/disclosure.md        at most 150 words, each sentence marked with the line of the pack that supports it
```

## The review (10 min)

- **Walkthrough, 4 minutes:** the pack, part by part, in your own words.
- **Questions, 6 minutes:** the reviewer selects three decisions from the pack, for example a field's decision, a
  licence verdict or a check's reviewer, and you justify each. A fix must be visible in the commit history.

## Rubric (100 points)

| Criterion | Points | What earns them |
|---|---|---|
| Data register | 25 | The brief annotated principle by principle; every field classified with a handling decision and a reason. A highest-sensitivity field misclassified fails the course, whatever the points |
| Personal data evidence | 15 | Recall per type on the labelled sample, the linkage result, and what therefore stays in-house |
| Licence register | 15 | Each asset judged against the stated use, each condition written as an action with an owner |
| Repository hygiene | 20 | Reports before and after; secrets out of the files and their rotation recorded; pinned, audited dependencies; an output allow-list; logs without complaint text; each fix its own commit |
| Ethics mapping and disclosure | 15 | A risk tier with its reason; seven principles mapped to checks that can fail, each with an owner and a different reviewer; a disclosure the pack supports |
| Review | 10 | Justifies the three decisions the reviewer selects |

Each piece of evidence is marked under one criterion only: the recall and linkage results under personal data
evidence, the subgroup result under the ethics mapping. The review marks the justification, not the decision again.

The pack is 70% of the course mark and the supervised scenario check 30%. Passing is 70% overall, with no
highest-sensitivity field misclassified.
