---
course: "Responsible Data and AI Practice for Builders"
code: "FND-AIC-104"
version: "2027.1.0"
deck: "day1"
day: 1
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fnd-aic-104/slides/day1.html"
---

# Responsible Data and AI Practice for Builders

## Day 1: Before the first line of code

Classify the data, test what masking hides, read the licences and clean the repository

#### [day1#title] Before the first line of code

*SDAIA Academy · Responsible Data and AI Practice for Builders*

Day 1: Classify the data, test what masking hides, read the licences and clean the repository

Data & AI Foundations Track · 2 teaching days + capstone day · 4 sessions · 4 labs · FND-AIC-104

#### [day1#one-build-five-checks] One assistant, made responsible before a line of it is written

*The course at a glance*

- **Day 1 · Before the code.** Classify its data, test what masking hides, read the licences, clean the repository.
- **Day 2 · Half a day.** Seven ethics principles become checks and a disclosure; then the scenario check.
- **Follow-up · The review.** Your responsible build pack, defended in ten minutes the week after.

> **Five labs, one pack.** Each lab produces one part of the build pack the review scores.

#### [day1#ai-policy-by-lab] Each lab states how much help an AI assistant may give

*How AI tools are used in this course*

| Level | Where | What it means |
| --- | --- | --- |
| **AI-off** | Lab 1.1, the scenario check | Your own judgement, on paper or in a CSV |
| **AI-tutor** | Labs 1.2, 1.3, 1.4 | Explain a clause, a pattern or a scan report; no data pasted in |
| **AI-full** | The disclosure in Lab 2.1 | May draft it; you check each sentence against the pack |

> **Only Public data goes into a generative AI tool.** The course data is synthetic, but you practise the habit as if it were real.

#### [day1#hamhim-optics] Hamhim Optics plans a complaint-triage assistant

*One case study, both days*

A fictional private chain of about 30 optical branches. The build team wants an assistant that reads each complaint, suggests a category and drafts a reply.

- **The complaints.** 400 synthetic complaints, Arabic and English, some quoting prescriptions and eye conditions.
- **The plan.** A ten-line build brief, a 24-field inventory, four candidate models and datasets.
- **The repository.** A first version built in a hurry, with its problems still in it.

#### [day1#setup-check] Run the setup check: three tools and the case files

*Before Session 1 reaches its lab*

- **git** and **uv** installed; Python comes through uv
- The course repository cloned; every lab runs from `labs/`
- The setup check reads every case file and prints **setup: ready**
- Lab 1.4 needs the network once: two small packages and a public advisory database

```bash
# file: terminal
git clone https://github.com/SDAIAAcademy/fnd-aic-104
cd fnd-aic-104/labs
uv run tools/setup_check.py
```

#### [day1#agenda] Before the first line of code

*Today*

- **Session 1 · Data protection principles and classification**: Where personal data enters an assistant, the principles that shape the build, and four levels that decide what may leave
- **Session 2 · Personal data in text and the limits of masking**: Rules that find identifiers, a recall you can measure, and a linkage that undoes masking
- **Session 3 · Licences and provenance**: What an open-weight model or a dataset lets you do, what it asks in return, and who owns what the assistant writes
- **Session 4 · Security hygiene for the repository**: Secrets out of code and history, pinned and audited dependencies, model output treated as untrusted input, logs without complaint text

### Session 1: Data protection principles and classification

#### [day1#s1] Data protection principles and classification

*Session 1*

- Trace personal data through a build: prompts, logs, stored replies and any training
- Annotate a build brief with lawful basis, minimisation, retention, transfer and breach notice
- Classify fields on four levels and decide which may reach an external model service

#### [day1#where-personal-data-goes] An assistant copies personal data into more places than the form

*Before any principle: follow the data*

1. **1 · Form** what the person types
2. **2 · Prompt** sent to a model
3. **3 · Reply** stored with the case
4. **4 · Log** kept for debugging
5. **5 · Training** if anyone keeps it

> **What goes wrong.** Teams review the form and forget steps 2 to 5: each is a copy with its own place, its own reader and its own retention.

#### [day1#principles-as-questions] Nine questions a build brief must answer

*The Personal Data Protection Law, as build questions*

| Principle | The question for the build | Where |
| --- | --- | --- |
| Lawful basis | Consent, or which exception? | Art. 5, 6 |
| Purpose | Is this use the purpose we collected for? | Art. 5, 10, 11 |
| Minimisation | Is each field the minimum needed? | Art. 11 |
| Retention | When is it destroyed? | Art. 18 |
| Transfer | Does any copy leave the Kingdom? | Art. 29 |
| Security | What protects each copy? | Art. 19 |
| Breach notice | Who is told, and how fast? | Art. 20 |
| Transparency | Does the notice say what the assistant does? | Art. 12, 13 |
| Rights | Can a person see, correct, ask to destroy? | Art. 4 |

#### [day1#health-is-sensitive] Health data is sensitive data, and legitimate interest does not cover it

*One category changes the lawful basis*

- **Sensitive data.** The Law's list includes health data, genetic and biometric data for identification, beliefs, ethnic origin, and security and criminal data.
- **Legitimate interest.** An exception to consent, available only when no sensitive data is processed and the person's rights are not prejudiced.

- **In an HR leave assistant.** A sick-leave note says why someone was absent. The leave dates alone are personal; the note is health data. One field moves the whole flow onto a different basis.

#### [day1#transfer-and-breach] A copy that leaves the Kingdom has conditions; a leak has 72 hours

*Two clocks a build must plan for*

- **Transfer.** Allowed for listed purposes and under conditions: no harm to national security or vital interests, an adequate level of protection abroad, and only the minimum personal data needed. A provider that does not name its country is a transfer until it does.
- **Breach notice.** The controller notifies the competent authority within 72 hours of becoming aware, when the incident may harm the data or the person, and tells the person without undue delay when it may harm them.

#### [day1#four-levels] The level follows the harm that disclosure would do

*The national Data Classification Policy*

| Level | Impact | Examples the policy gives |
| --- | --- | --- |
| Top Secret | High | National interests, exceptionally serious and irreparable harm |
| Secret | Medium | Serious harm, such as significant harm to a group of people's lives |
| Restricted | Low | Personally identifiable information, an individual's medical file, internal procedures, security designs |
| Public | None | Published reports, announcements, anything on the organisation's website |

The policy applies to public entities. Hamhim is private and adopts the four levels as its own rule.

#### [day1#three-rules] Personal means Restricted at least; unclassified means Restricted; the highest part wins

*Rules that settle most fields*

- **Personal.** Names, ID numbers, phone and account numbers sit in the policy's Restricted examples. No name is needed: a date and a place can single someone out.
- **Not yet classified.** Data nobody has classified is treated as Restricted until someone does.
- **The highest part.** A set that mixes levels takes the highest. A Public list in one prompt with one Restricted record makes a Restricted prompt.

#### [day1#what-may-leave] Only Public data that names nobody may reach an external model service

*The decision the lab asks for*

| Field is | Decision |
| --- | --- |
| Public, names nobody | **external**: may go to the outside service |
| Restricted, needed for the task | **in-house**: only a model Hamhim serves, or one under a contract keeping data in the Kingdom and out of training |
| Not needed, or Secret and above | **none**: reaches no model |

> **Whose rule.** The government guideline tells staff of government entities to keep data classified Restricted or higher out of generative AI tools and to use them on Public data. The table is Hamhim's own rule built on it.

#### [day1#worked-hr-register] Four fields, four answers, each with a reason

*A parallel example: an HR leave assistant*

| Field | Level | Personal | Sensitive | Decision |
| --- | --- | --- | --- | --- |
| Published public-holiday calendar | Public | no | no | external |
| Leave dates of one employee | Restricted | yes | no | in-house |
| Sick-leave note | Restricted | yes | yes | none |
| Payroll account number | Restricted | yes | no | none |

The note is **none**, not in-house: the assistant schedules cover; it never needs the reason for an absence.

#### [day1#check-classify] Which decision fits this field?

*Checkpoint*

**Question:** An HR assistant drafts shift rosters. One field is the employee's emergency contact: a relative's name and mobile number. Which entry belongs in the register?

- A. Public, not personal, external
- B. Restricted, personal, in-house
- C. Restricted, personal, none
- D. Restricted, sensitive, none

#### [day1#lab-1-1] A classification register

Lab 1.1 · 60 min

Annotate the assistant's brief principle by principle, then classify 24 fields of a synthetic inventory and give each a handling decision, without AI help

[D1_1_classification_register.html](https://sdaiaacademy.github.io/fnd-aic-104/labs/D1_1_classification_register.html)

- [ ] Annotate the brief: mark the data protection principle each line touches (10 min)
- [ ] Classify the 24 fields: level, personal, sensitive (18 min)
- [ ] Give each field a handling decision: external service, in-house model or no model (12 min)
- [ ] Run the register linter and fix every rule it flags (10 min)
- [ ] Compare with a neighbour and write down why you differ on three fields (10 min)
- [ ] ✱ Stretch: Classify the whole prompt the assistant would send for one complaint, as a combined dataset

### Session 2: Personal data in text and the limits of masking

#### [day1#s2] Personal data in text and the limits of masking

*Session 2*

- Measure a rule-based detector's recall per identifier type on a labelled sample
- Explain why pseudonymised text is still personal data
- Link a masked export to public posts and count the people re-identified

#### [day1#debrief-1-1] Most of Hamhim's fields reach no model at all

*Debrief · Lab 1.1*

- **14** of 24 fields: none
- **6** in-house
- **4** external, all published

> **The disputed seven.** Complaint text, national ID, prescription, eye-condition note, IBAN, card number and the request log are the highest-sensitivity fields: none may be Public or external.

#### [day1#rules-find-shapes] A rule finds the shape of an identifier, not its meaning

*Personal data detection, the simple way*

```python
# file: rules.py
RULES = {
    "email":  r"[\w.+-]+@[\w-]+\.[\w.]+",
    "mobile": r"(?<!\d)05\d{7}(?!\d)",
}
# HR message: "call me on 053214768"
# found: mobile 053214768
```

- **Cheap and local.** Runs on a laptop; the text never leaves it.
- **Literal.** It finds exactly the forms you wrote, and nothing else.

#### [day1#recall-is-measured] Recall is measured on labelled text, one type at a time

*How good is a detector?*

| Labelled in 5 HR messages | Found? |
| --- | --- |
| `053214768` | yes |
| `053 214 768` | no |
| `٠٥٣٢١٤٧٦٨` | no |
| an e-mail | yes |
| an e-mail | yes |

- **1 of 3** mobile recall 0.33
- **2 of 2** e-mail recall 1.00

#### [day1#what-rules-miss] Names and health details have no shape

*What no pattern will catch*

- **Names.** "Thanks, Fulana" and «أنا فلانة» have no pattern a rule can rely on.
- **Health.** A keyword list finds the words on the list. A new phrasing walks past it.
- **Context.** "The tall optometrist at the north branch" names someone without a name.

> **What goes wrong.** A detector reported as "96% recall" counts identifiers only. The text it passes still names and diagnoses people.

#### [day1#pseudonymised-is-personal] Pseudonymised data is still personal data

*The national guideline on masking*

- **Pseudonymisation · «الترميز».** Identifiers replaced by codes; the key kept apart. It protects, and the data remains personal data under the Law.
- **Anonymisation · «إخفاء الهوية».** Re-identification made impossible and checked by an impact assessment. Only then is the data outside the Law.

> **For the register.** Masking does not move a field from Restricted to Public by itself. Evidence has to.

#### [day1#linkage] Join the masked rows to anything public on what they still share

*How masking is undone*

1. **Masked export** code · team · date · reason
2. **Join on** team and date
3. **Public post** "Back at the north office after my leave on 3 May! Fulana"

> **One match, one name.** When a team and a date fit one post only, the code now has a name, and the leave reason with it.

#### [day1#check-masking] Can the masked file go out?

*Checkpoint*

**Question:** An HR team masks names and ID numbers in a leave export. The file still has team, date and leave type. A colleague wants to send it to an external AI service. What is the sound answer?

- A. Not as Public: it is still personal data until linkage is ruled out
- B. Yes: without names or IDs it is no longer personal data
- C. Yes, once the provider promises in writing not to train any model on it
- D. Only after classifying it as Secret

#### [day1#lab-1-2] Detection and a re-identification attempt

Lab 1.2 · 60 min

Improve a rule-based detector on 60 labelled complaints, then link a masked export to public review posts

[D1_2_detection_reidentification.html](https://sdaiaacademy.github.io/fnd-aic-104/labs/D1_2_detection_reidentification.html)

- [ ] Run the starter detector and read its recall per type (8 min)
- [ ] Add rules for the identifier types it misses and measure again (17 min)
- [ ] List the misses no rule can catch: names and health details (8 min)
- [ ] Link the masked export to the review posts (17 min)
- [ ] Decide what the masked text may be classified as (10 min)
- [ ] ✱ Stretch: Coarsen the visit date to the month and count how many links survive

### Session 3: Licences and provenance

#### [day1#s3] Licences and provenance

*Session 3*

- Read a licence identifier and the conditions it carries
- Mark an asset permitted, conditional or blocked against a stated use
- Turn each condition into an action with an owner

#### [day1#debrief-1-2] Every identifier found, and 49 people named anyway

*Debrief · Lab 1.2*

| Item | Value |
| --- | --- |
| Identifiers, reference rules | 1.00 |
| Health details | 0.72 |
| Names | 0.20 |

Joining the masked export to the review posts on branch, date and product gave 55 rows exactly one name: 49 right, 6 wrong.

#### [day1#three-kinds-of-assets] Code, model weights and datasets each carry their own licence

*What a build takes from others*

- **Code.** Libraries and tools: licences most teams already check.
- **Model weights.** Open-weight models: standard licences or custom ones with use rules.
- **Data.** Datasets and word lists: often Creative Commons, sometimes "research only".

> **The question is always the same.** Does this licence allow what we plan to do with this asset: run it, change it, train with it, share it?

#### [day1#spdx-identifiers] An SPDX identifier names one licence text; LicenseRef- marks one that is not listed

*Naming a licence exactly*

| Identifier | Licence |
| --- | --- |
| `MIT` | MIT License |
| `CC-BY-SA-4.0` | Creative Commons Attribution Share Alike 4.0 |
| `CC-BY-ND-4.0` | Creative Commons Attribution No Derivatives 4.0 |
| `LicenseRef-…` | Any licence not on the list: read it in full |

"Open" on a model page is not an identifier. Write the exact one in the register.

#### [day1#permissive-and-notices] Permissive licences attach their conditions to sharing

*A permissive licence still asks for something*

- **Apache License 2.0 (on redistribution).**
  - give recipients a copy of the licence
  - mark modified files
  - keep the notices
  - carry the NOTICE file's attributions
- **What that means in a build.** Run and modify freely. The day you ship it to another company, the notices go with it. Keep them beside the files from the start.

#### [day1#creative-commons] BY asks for credit when you share; NC forbids commercial purposes

*Datasets under Creative Commons*

- **BY · Attribution.** When you share the material, even modified: credit the creator, name the licence with a link, say if you changed it.
- **NC · NonCommercial.** "Not primarily intended for or directed towards commercial advantage or monetary compensation". A company's product is commercial even if the data is never sold.

> **Also: SA** requires sharing adaptations under the same licence; **ND** forbids sharing adaptations at all.

#### [day1#custom-model-licences] Custom model licences add rules about scale, use and outputs

*Open-weight models with their own terms*

| Kind of clause | A typical shape | What to check |
| --- | --- | --- |
| Scale | A separate licence above a user count | Your users, honestly counted |
| Acceptable use | Uses that are forbidden | Every feature you plan |
| Outputs | Limits on training other models with them | Every plan to "keep it for later" |
| Notice | A line in your documentation | Where users will see it |

#### [day1#provenance-and-outputs] Where did the data come from, and who owns what the model writes?

*Two questions licences do not answer*

- **Provenance.** A dataset card that says "copied from a public forum, usernames kept" has a personal data problem whatever its licence. A model card with no training data list leaves a question open.
- **Outputs.** The US Copyright Office concluded in 2025 that copyright does not extend to purely AI-generated material, and that prompts alone do not give enough control. A service's terms say what it claims.

#### [day1#three-verdicts] Permitted, conditional or blocked, and an action for each condition

*What the register records*

| Verdict | Meaning | A parallel example |
| --- | --- | --- |
| **permitted** | The planned use is allowed with routine notices | An MIT parser used in-house |
| **conditional** | Allowed only if something is done | A CC-BY-SA glossary shared with a partner: share the adaptation under the same licence |
| **blocked** | The planned use is not allowed | A CC-BY-ND list we must edit before shipping |

#### [day1#check-licence] What does this licence say about this use?

*Checkpoint*

**Question:** A private clinic chain wants to adapt a CC-BY-ND-4.0 medical glossary, adding its own terms, and give the adapted file to a partner clinic. What goes in the register?

- A. Conditional: credit the creator and link the licence
- B. Blocked: a company cannot use it commercially
- C. Permitted: the chain is only adding terms
- D. Blocked: sharing an adapted version is not allowed

#### [day1#lab-1-3] A licence register

Lab 1.3 · 60 min

Judge two models and two datasets against Hamhim's stated use and write each condition as an action

[D1_3_licence_register.html](https://sdaiaacademy.github.io/fnd-aic-104/labs/D1_3_licence_register.html)

- [ ] Read the use description and the four asset cards (10 min)
- [ ] Look up each licence identifier in the SPDX licence list (8 min)
- [ ] Mark each asset permitted, conditional or blocked against the stated use (17 min)
- [ ] Write each condition as an action with an owner (15 min)
- [ ] Run the register linter and settle what it flags (10 min)
- [ ] ✱ Stretch: Read the model service terms excerpt and say who holds the rights in the replies the assistant drafts

### Session 4: Security hygiene for the repository

#### [day1#s4] Security hygiene for the repository

*Session 4*

- Find secrets in a working tree and in its history, and say why rotation comes first
- Pin dependencies and audit them against public advisories
- Check a model's output against an allow-list before the program acts on it

#### [day1#debrief-1-3] One permitted, one blocked, two conditional

*Debrief · Lab 1.3*

| Asset | Licence | Verdict | The action |
| --- | --- | --- | --- |
| A, classifier | `Apache-2.0` | permitted | Keep LICENSE and NOTICE with the files |
| B, complaints dataset | `CC-BY-NC-4.0` | blocked | Find commercially licensed data |
| C, word list | `CC-BY-4.0` | conditional | Credit, link, "adapted by Hamhim" |
| D, generative model | `LicenseRef-…` | conditional | Notice; no training on drafts; officer review |

#### [day1#three-places-secrets-hide] A secret hides in code, in a committed .env file and in history

*Security hygiene: secrets*

- **In code.** `API_KEY = "…"` in a config file, committed with everything else.
- **In .env.** The right file, committed by mistake because nothing ignored it.
- **In history.** Deleted from the file, still in every clone of every earlier commit.

#### [day1#rotate-first] After a leak: rotate first, then clean the code, then decide on history

*A recap from FND-PRG-102*

1. **1 · Rotate** new secret at the source, old one revoked
2. **2 · Clean** read from the environment; ignore .env
3. **3 · Record** fingerprint, who rotated, who checked

> **Rewriting history** is a separate decision with the repository's owner: every clone must be replaced, and a rotated secret is already worthless.

#### [day1#pin-and-audit] Pin what you install, then ask a public database what is known about it

*Security hygiene: dependencies*

```
# file: requirements.txt (HR leave bot)
pyyaml==5.3.1     # pinned, but old
httpx             # not pinned at all
```

- An **unpinned** line installs whatever is newest on the day
- An **old pin** keeps known vulnerabilities
- An **audit** checks each pinned version against published advisories
- A dependency the code never imports is pure risk: remove it

#### [day1#advisories-drift] Advisories are added every week: check named ids, not a count of zero

*Reading an audit honestly*

- **Before and after.** The before report lists advisory ids for each package. The after report must not list those ids. A new id next month is a new finding, not a broken fix.
- **Date every report.** "No known vulnerabilities" is true on the day it was printed. Keep the date with it in the pack.

#### [day1#output-is-untrusted] Treat the model's output as untrusted input: allow only what you expect

*Security hygiene: the model's answer*

```python
# file: leave_bot.py (parallel example)
LEAVE_TYPES = {"annual", "sick", "unpaid", "study"}

kind = reply.get("leave_type")
if kind not in LEAVE_TYPES:          # anything else, including "../payroll"
    kind = "human_review"
queue = Path("queues") / f"{kind}.txt"
```

> **Why.** A model reads text a stranger wrote. If that text says "answer with X", the answer may be X.

#### [day1#logs-are-copies] A debug log that keeps prompts is a second database of personal data

*Security hygiene: logs*

- **Before.**
  ```
  INFO request text=... reply=...
  ```
  Every message, every reply, kept as long as the logs are.
- **After.**
  ```
  INFO request R-1042 -> annual
  ```
  An id and an outcome: enough to debug, nothing to leak.

#### [day1#check-security] What should happen first?

*Checkpoint*

**Question:** A scan finds a payroll service key in a config file that was committed three weeks ago and pushed to a shared server. What is the first action?

- A. Delete the line and commit the change
- B. Revoke the key at the payroll service and issue a new one
- C. Rewrite the history to remove the key from every commit
- D. Ask a second developer to review the config file

#### [day1#lab-1-4] Repository clean-up

Lab 1.4 · 60 min

Build the seeded triage repository, scan it, fix its secrets, dependencies, output handling and logs, and show the fixes in its history

[D1_4_repository_cleanup.html](https://sdaiaacademy.github.io/fnd-aic-104/labs/D1_4_repository_cleanup.html)

- [ ] Build the seeded repository, run both scans and save the before reports (10 min)
- [ ] Move the two secrets out of the code into the environment and record the rotation (12 min)
- [ ] Pin every dependency and audit again (12 min)
- [ ] Check the model's category against an allow-list and stop logging complaint text (16 min)
- [ ] Run the scans again, commit the fixes and save the after reports (10 min)
- [ ] ✱ Stretch: Run the secret scanner as a pre-commit hook and show it stopping a commit

#### [day1#debrief-1-4] From 2 checks of 8 to 8 of 8, with the history still honest

*Debrief · Lab 1.4*

- **3 → 0** secrets in tracked files
- **3** in history, recorded as rotated
- **4 → 0** advisories on the old pin, on 25 Nov 2026

The planted complaint now lands in `human_review`; the log keeps ids and categories only.

#### [day1#wrap-up] Decide before you build

*Day 1 · Three things to keep*

- **Classify every copy.** The prompt, the reply and the log each need a level and a decision.
- **Masking is a claim.** Measure recall and try a linkage before you believe it.
- **Evidence in history.** Before and after reports, and fixes a reviewer can read commit by commit.

#### [day1#next] Bring your registers and your cleaned repository

*For the half day*

- Day 2 maps the seven AI ethics principles onto this build
- Then the scenario check: 60 minutes, on paper, AI-off
- The lab starts from the project plan in `labs/data/ethics/`
