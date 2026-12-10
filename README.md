<!-- academy:title -->
# Responsible Data and AI Practice for Builders

الممارسة المسؤولة للبيانات والذكاء الاصطناعي لبناة الأنظمة

Data & AI Foundations Track · SDAIA Academy · FND-AIC-104 · Level 100

Classify a build's data, test what masking hides, check licences, clean a repository and turn ethics principles into checks before an AI assistant is written

Participants make a synthetic build, a complaint-triage assistant that calls a language model, responsible before it is written: they classify its data, decide what may go to an external model service, check licences, turn ethics principles into checks, clean a seeded repository and write the user disclosure. DEV-SEC-201 and DEV-SEC-303 go deeper.

**Format:** Workshop: one and a half days with labs and a tracked follow-up task

**Course page:** https://sdaiaacademy.github.io/fnd-aic-104/
<!-- /academy:title -->

## Outcomes

| | Outcomes | Level | Evidence |
|---|---|---|---|
| LO1 | Explain the data protection principles that shape a build, from lawful basis to transfer and breach notice, given a brief for the case-study assistant | Awareness | the brief annotated principle by principle |
| LO2 | Classify project data by sensitivity and decide what may go to an external model service, given a synthetic inventory and a four-level scheme | Applied | a register with a handling decision per field |
| LO3 | Analyse model and dataset licences, including attribution and non-commercial terms, against a stated use, given four licences and a use description | Applied | a register marking each asset permitted, conditional or blocked |
| LO4 | Identify the build check and user disclosure that each AI ethics principle requires, given seven principles and the project plan | Awareness | a mapping table and a disclosure statement |
| LO5 | Apply security hygiene to a repository: remove secrets, pin and audit dependencies, validate model output, given a seeded repository | Applied | scan reports before and after, with fixes in the commit history |

<!-- academy:units -->
## Units

| Unit | Title | Sessions | Slides |
|---|---|---|---|
| Day 1 | Before the first line of code | Data protection principles and classification; Personal data in text and the limits of masking; Licences and provenance; Security hygiene for the repository | [`slides/day1.html`](slides/day1.html) |
| Day 2 | Principles as checks | Ethics principles as build checks | [`slides/day2.html`](slides/day2.html) |
| Capstone | Capstone: a responsible build pack and its review |  | [`slides/capstone.html`](slides/capstone.html) |
<!-- /academy:units -->

## Case study

**Hamhim Optics Company** (شركة حِمحِم للبصريات) is a fictional private optical retail chain with about 30 branches across the five sectors of an unnamed city. Its build team plans a complaint-triage assistant that reads each complaint, suggests a category and an urgent flag, and drafts a reply an officer approves. Every file is synthetic, written with seed 104 by `labs/_tools/prepare_data.py`: a ten-line build brief, a 24-field data inventory, 400 complaints in Arabic and English with planted identifiers, names and health details, a masked export with 150 public review posts, four asset cards and an invented model licence, a seeded triage repository built by `labs/kit/make_triage_repo.py`, and a pilot triage log. Every national ID, mobile number, IBAN and card number is invalid on purpose (a wrong length or a failing check digit), and people appear by first name or by role only. The triage repository calls a scripted stand-in model, so no language model runs in the labs.

Hamhim is a private company: the Personal Data Protection Law applies to it directly. The Data Classification Policy is addressed to public entities and the Generative AI Guidelines for Government to government staff; Hamhim adopts their four levels and their rule on what may go into a generative AI tool as its own rules (`labs/data/handling_rules.md`), and the course labels them so.

<!-- academy:labs -->
## Labs

Every lab is a page in `labs/`, opened from the course page and from the lab slide of its session.

| | Session | Lab | File |
|---|---|---|---|
| 1.1 | Day 1 · Session 1 | A classification register | [`D1_1_classification_register.html`](labs/D1_1_classification_register.html) |
| 1.2 | Day 1 · Session 2 | Detection and a re-identification attempt | [`D1_2_detection_reidentification.html`](labs/D1_2_detection_reidentification.html) |
| 1.3 | Day 1 · Session 3 | A licence register | [`D1_3_licence_register.html`](labs/D1_3_licence_register.html) |
| 1.4 | Day 1 · Session 4 | Repository clean-up | [`D1_4_repository_cleanup.html`](labs/D1_4_repository_cleanup.html) |
| 2.1 | Day 2 · Session 1 | Ethics mapping and disclosure | [`D2_1_ethics_mapping.html`](labs/D2_1_ethics_mapping.html) |
<!-- /academy:labs -->

## Capstone

A responsible build pack for the case study or their own project, defended in a ten-minute review.

**Submission:** individual. A link to a public GitHub repository holding the pack: the annotated brief, the classification register, the detection evidence, the licence register, the cleaned triage repository with its scan reports before and after and its fixes in the commit history, the ethics mapping and the user disclosure. A participant who uses their own project uses synthetic data only. The review lasts ten minutes: four of walkthrough, then six in which the participant justifies three decisions the reviewer selects. The brief, the pack template and the rubric are in [`labs/capstone/README.md`](labs/capstone/README.md).

| Rubric criterion | Points |
|---|---|
| Data register: the brief annotated principle by principle; every field classified with a handling decision; no highest-sensitivity field misclassified | 25 |
| Personal data evidence: detector recall per type on the labelled sample, the linkage result, and what therefore stays in-house | 15 |
| Licence register: each asset permitted, conditional or blocked against the stated use, each condition written as an action with an owner | 15 |
| Repository hygiene: scan reports before and after; secrets out of the files and their rotation recorded; pinned, audited dependencies; an output allow-list; logs without complaint text; all visible in the commit history | 20 |
| Ethics mapping and disclosure: a risk tier with its reason; the seven principles mapped to checks, each with an owner and a different reviewer; a disclosure every sentence of which the pack supports | 15 |
| Review: justifies the three decisions the reviewer selects | 10 |

Each piece of evidence is marked under one criterion only: the recall table and the linkage count under personal data evidence, not again under the register; the subgroup result under the ethics mapping, not under hygiene.

## Assessment

| Component | Weight |
|---|---|
| Supervised AI-off scenario check on handling decisions | 30% |
| Responsible build pack with review | 70% |

- **Passing:** 70% overall, with no highest-sensitivity field misclassified
- **Authenticity:** The participant justifies three decisions the reviewer selects; fixes must appear in the commit history
- **Certificate:** completion with assessed work

The scenario check is held on paper after the Day 2 session: 60 minutes, without devices. Its items stay with the trainer; practice questions for every outcome are in [`assessments/bank.json`](assessments/bank.json). At Hamhim the highest-sensitivity fields are those holding health details and the identifiers that open an account or move money (national ID, IBAN, card number), with the free complaint text and the request log that copies it. A field is misclassified when it is marked Public, marked not personal, or given a decision that lets it reach a model it may not reach.

## AI policy

AI-off for the scenario check and the classification register; AI-tutor for licences and scan output; AI-full for drafting the disclosure, checked against the build pack.

The course sets one level the entry leaves open: Lab 1.2 is AI-tutor for the regular expressions only, with no complaint text pasted into an assistant. Only data classified Public goes into a generative AI tool, as section 3.5 of SDAIA's Generative Artificial Intelligence Guidelines for Government sets for government staff; the course's data is synthetic, and participants practise the habit as if it were real.

## Responsible use

The whole course is responsible-use content, each part practised on the case study; data is synthetic, and the re-identification attempt shows the limits of masking

## Hours

| Part | Hours | Minutes as planned |
|---|---|---|
| Instruction | 4 | 240: five sessions, each 48 minutes of ideas, a checkpoint and the debrief of the lab before |
| Lab | 5 | 300: five labs of 60 minutes |
| Guided self-study | 1 | 60: pre-work 20 (read the brief, run the setup check), then the follow-up task 40 (assemble the build pack) |
| Assessment | 1 | 60: the scenario check on paper, after the Day 2 session |
| Capstone | 1 | 60 per reviewer: five reviews of 10 minutes, each with 2 minutes of changeover |
| **Total** | **12** | **720** |

Day 1 holds four sessions of 108 minutes; the half day of Day 2 holds one session and the scenario check. The reviews are held in the week after: a cohort of twenty in four blocks of five, in parallel with four reviewers or one after the other with one.

## How the labs run

Every lab is a page of steps; the work happens in a terminal in `labs/`, in CSV files and in git. The tools are single-file Python scripts run with `uv run`, and each lab's solution is a script in `labs/solutions/` that prints PASS. See [`labs/README.md`](labs/README.md).

## Prerequisites

- Has run a small Python project under version control (FND-PRG-102 or equivalent)

<!-- academy:tools -->
## Tools

Each line is a capability; the examples are interchangeable.

- **Secret and dependency scanning:** gitleaks, OSV-Scanner, pip-audit
- **Personal data detection:** Presidio, regular-expression rules
- **Licence references:** the SPDX licence list, model and dataset cards
<!-- /academy:tools -->

<!-- academy:sources -->
## Sources

### National references

- [SDAIA: Personal Data Protection Law (English)](https://sdaia.gov.sa/en/SDAIA/about/Documents/PersonalDataProtectionLaw.pdf)
- [سدايا: نظام حماية البيانات الشخصية (العربية)](https://sdaia.gov.sa/ar/SDAIA/about/Documents/PersonalDataProtectionLawAr.pdf)
- [SDAIA: Implementing Regulation of the Personal Data Protection Law (English)](https://sdaia.gov.sa/en/SDAIA/about/Documents/ImplementingRegulationPersonalDataProtectionLaw.pdf)
- [سدايا: اللائحة التنفيذية لنظام حماية البيانات الشخصية (العربية)](https://sdaia.gov.sa/ar/SDAIA/about/Documents/ImplementingRegulationPersonalDataProtectionLawAr.pdf)
- [SDAIA: Personal Data Destruction, Anonymization and Pseudonymisation Guideline (English)](https://sdaia.gov.sa/Documents/PersonalDataDestructionAnonymizationAndEncryptionGuideline.pdf)
- [سدايا: دليل إتلاف البيانات الشخصية وإخفاء الهوية والترميز (العربية)](https://sdaia.gov.sa/Documents/PersonalDataDestructionAnonymizationAndPseudonymisationGuidelineAR.pdf)
- [NDMO, SDAIA: Data Classification Policy (English)](https://sdaia.gov.sa/en/SDAIA/about/Documents/DataClassificationPolicy.pdf)
- [مكتب إدارة البيانات الوطنية، سدايا: سياسة تصنيف البيانات (العربية)](https://sdaia.gov.sa/ar/SDAIA/about/Documents/DataClassificationPolicyAr.pdf)
- [NDMO, SDAIA: Data Sharing Policy (English)](https://sdaia.gov.sa/en/SDAIA/about/Documents/DataSharingPolicyEN.pdf)
- [مكتب إدارة البيانات الوطنية، سدايا: سياسة مشاركة البيانات (العربية)](https://sdaia.gov.sa/ar/SDAIA/about/Documents/DataSharingPolicyAR.pdf)
- [SDAIA: AI Ethics Principles (English)](https://sdaia.gov.sa/en/SDAIA/about/Documents/ai-principles.pdf)
- [سدايا: مبادئ أخلاقيات الذكاء الاصطناعي (العربية)](https://sdaia.gov.sa/ar/SDAIA/about/Documents/ai-principles.pdf)
- [SDAIA: Generative Artificial Intelligence Guidelines for Government (English)](https://sdaia.gov.sa/en/SDAIA/about/Files/GenAIGuidelinesForGovernmentENCompressed.pdf)
- [سدايا: مبادئ الذكاء الاصطناعي التوليدي للجهات الحكومية (العربية)](https://sdaia.gov.sa/ar/SDAIA/about/Files/GenAIGuidelinesForGovernmentARCompressed.pdf)
- [National Cybersecurity Authority: Essential Cybersecurity Controls ECC-2:2024 (English)](https://cdn.nca.gov.sa/api/files/public/upload/86e09090-44e4-481f-bc28-355673607654_ECC--2024-EN.pdf)
- [الهيئة الوطنية للأمن السيبراني: الضوابط الأساسية للأمن السيبراني (العربية)](https://cdn.nca.gov.sa/api/public/cms/files/e4c81aa9-a609-4823-abab-347283e29731_ECC-2-2024-AR-19092024-.pdf)

### Licences and outputs

- [SPDX License List](https://spdx.org/licenses/)
- [SPDX Specification 2.3.1: other licensing information detected](https://spdx.github.io/spdx-spec/v2.3.1/other-licensing-information-detected/)
- [Apache License, Version 2.0](https://www.apache.org/licenses/LICENSE-2.0)
- [Creative Commons Attribution-NonCommercial 4.0 International, legal code](https://creativecommons.org/licenses/by-nc/4.0/legalcode.en)
- [US Copyright Office: Copyright and Artificial Intelligence, Part 2: Copyrightability (2025)](https://www.copyright.gov/ai/Copyright-and-Artificial-Intelligence-Part-2-Copyrightability-Report.pdf)

### Tools

- [pip-audit on PyPI](https://pypi.org/project/pip-audit/)
- [gitleaks](https://github.com/gitleaks/gitleaks)
- [OSV-Scanner](https://github.com/google/osv-scanner)
- [Presidio: installation](https://presidio.dataprivacystack.org/installation/)
<!-- /academy:sources -->

## National references

The course states only what it read in these texts, in its own words, and names the passage in the speaker notes. The Arabic is the official text of each; the English and Arabic editions were compared for the passages named below as compared, and the other passages cited were read in English. All were fetched on 25 November 2026; the course cites each as SDAIA or the National Cybersecurity Authority publishes it on that day.

- **Personal Data Protection Law (PDPL) and its implementing regulations.** The Law: https://sdaia.gov.sa/ar/SDAIA/about/Documents/PersonalDataProtectionLawAr.pdf (Arabic), https://sdaia.gov.sa/en/SDAIA/about/Documents/PersonalDataProtectionLaw.pdf (English); Articles 1, 4 to 6, 10 to 13, 18 to 20 and 29 compared in Arabic. The Implementing Regulation, which comes into force with the Law: https://sdaia.gov.sa/ar/SDAIA/about/Documents/ImplementingRegulationPersonalDataProtectionLawAr.pdf (Arabic), https://sdaia.gov.sa/en/SDAIA/about/Documents/ImplementingRegulationPersonalDataProtectionLaw.pdf (English); Article 24, notice of a breach within 72 hours, compared in Arabic. SDAIA's Personal Data Destruction, Anonymization and Pseudonymisation Guideline: https://sdaia.gov.sa/Documents/PersonalDataDestructionAnonymizationAndPseudonymisationGuidelineAR.pdf (Arabic), https://sdaia.gov.sa/Documents/PersonalDataDestructionAnonymizationAndEncryptionGuideline.pdf (English); its sections on anonymisation and pseudonymisation («الترميز»: pseudonymised data remain personal data) compared in Arabic. The course cites the Law and its Implementing Regulation as SDAIA publishes them on the day they were fetched, which is the text in force.
- **National Data Management Office (NDMO) classification and sharing policies.** The Data Classification Policy: https://sdaia.gov.sa/ar/SDAIA/about/Documents/DataClassificationPolicyAr.pdf (Arabic), https://sdaia.gov.sa/en/SDAIA/about/Documents/DataClassificationPolicy.pdf (English); section 1.3 and Table 1, the four levels and their impact, compared in Arabic (the Arabic sets Secret at harm to "a group of individuals"); principle 4 («المستوى الأعلى من الحماية») and section 1.4 (unclassified data treated as «مقيّدة») compared in Arabic. The Data Sharing Policy: https://sdaia.gov.sa/ar/SDAIA/about/Documents/DataSharingPolicyAR.pdf (Arabic), https://sdaia.gov.sa/en/SDAIA/about/Documents/DataSharingPolicyEN.pdf (English); principles 4 to 8 compared in Arabic. Both policies are addressed to public entities; Hamhim applies them as its own rules.
- **SDAIA AI Ethics Principles.** https://sdaia.gov.sa/ar/SDAIA/about/Documents/ai-principles.pdf (Arabic), https://sdaia.gov.sa/en/SDAIA/about/Documents/ai-principles.pdf (English); the names of the seven principles and the four risk levels compared in Arabic.
- **SDAIA generative AI guidelines.** The Generative Artificial Intelligence Guidelines for Government: https://sdaia.gov.sa/ar/SDAIA/about/Files/GenAIGuidelinesForGovernmentARCompressed.pdf (Arabic), https://sdaia.gov.sa/en/SDAIA/about/Files/GenAIGuidelinesForGovernmentENCompressed.pdf (English); section 3.5, items 1 and 3, compared in Arabic, which lists the levels kept out of these tools as «مقيد، وسري، وسري للغاية». The guidelines are addressed to government staff; Hamhim applies the rule as its own.
- **National Cybersecurity Authority Essential Cybersecurity Controls.** ECC-2:2024 is the edition in force: https://cdn.nca.gov.sa/api/public/cms/files/e4c81aa9-a609-4823-abab-347283e29731_ECC-2-2024-AR-19092024-.pdf (Arabic), https://cdn.nca.gov.sa/api/files/public/upload/86e09090-44e4-481f-bc28-355673607654_ECC--2024-EN.pdf (English); control 1-6-3 compared in Arabic. The address https://nca.gov.sa/ecc-en.pdf still serves the earlier ECC-1:2018. The controls bind government entities and private owners of critical national infrastructure; Hamhim is neither and applies the control as good practice.
