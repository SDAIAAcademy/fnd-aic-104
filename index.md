---
course: "Responsible Data and AI Practice for Builders"
code: "FND-AIC-104"
version: "2027.1.0"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fnd-aic-104/index.html"
---

# Responsible Data and AI Practice for Builders

الممارسة المسؤولة للبيانات والذكاء الاصطناعي لبناة الأنظمة

Data & AI Foundations Track · 2 teaching days + capstone day · 12 hours · Level 100

Classify a build's data, test what masking hides, check licences, clean a repository and turn ethics principles into checks before an AI assistant is written

Participants make a synthetic build, a complaint-triage assistant that calls a language model, responsible before it is written: they classify its data, decide what may go to an external model service, check licences, turn ethics principles into checks, clean a seeded repository and write the user disclosure. DEV-SEC-201 and DEV-SEC-303 go deeper.

**Who it is for:** Beginners. Graduates, career changers and computing professionals preparing for Developer or Specialist courses, who can run a Python notebook but have not yet studied AI methods.

**Format:** Workshop: one and a half days with labs and a tracked follow-up task

## The case study

**Hamhim Optics Company.** A fictional private optical retail chain (شركة حِمحِم للبصريات) with about 30 branches in the five sectors of an unnamed city, whose build team plans a complaint-triage assistant that calls a language model. Every file is synthetic, written with seed 104: a data inventory, 400 complaints in Arabic and English with planted identifiers and health details, a masked export with public review posts, four asset cards, a seeded repository and a pilot triage log; every identifier is format-invalid on purpose and people appear by first name or role only.

## The course

### Day 1: Before the first line of code

Slides: https://sdaiaacademy.github.io/fnd-aic-104/slides/day1.md

- **Session 1: Data protection principles and classification**
  - Trace personal data through a build: prompts, logs, stored replies and any training
  - Annotate a build brief with lawful basis, minimisation, retention, transfer and breach notice
  - Classify fields on four levels and decide which may reach an external model service
  - [Lab 1.1: A classification register (60 min)](https://sdaiaacademy.github.io/fnd-aic-104/labs/D1_1_classification_register.html)
- **Session 2: Personal data in text and the limits of masking**
  - Measure a rule-based detector's recall per identifier type on a labelled sample
  - Explain why pseudonymised text is still personal data
  - Link a masked export to public posts and count the people re-identified
  - [Lab 1.2: Detection and a re-identification attempt (60 min)](https://sdaiaacademy.github.io/fnd-aic-104/labs/D1_2_detection_reidentification.html)
- **Session 3: Licences and provenance**
  - Read a licence identifier and the conditions it carries
  - Mark an asset permitted, conditional or blocked against a stated use
  - Turn each condition into an action with an owner
  - [Lab 1.3: A licence register (60 min)](https://sdaiaacademy.github.io/fnd-aic-104/labs/D1_3_licence_register.html)
- **Session 4: Security hygiene for the repository**
  - Find secrets in a working tree and in its history, and say why rotation comes first
  - Pin dependencies and audit them against public advisories
  - Check a model's output against an allow-list before the program acts on it
  - [Lab 1.4: Repository clean-up (60 min)](https://sdaiaacademy.github.io/fnd-aic-104/labs/D1_4_repository_cleanup.html)

### Day 2: Principles as checks

Slides: https://sdaiaacademy.github.io/fnd-aic-104/slides/day2.md

- **Session 1: Ethics principles as build checks**
  - Place a build on a risk tier and say what that tier asks
  - Turn each of the seven principles into a check with evidence, an owner and a reviewer
  - Write a user disclosure that every sentence of the build pack supports
  - [Lab 2.1: Ethics mapping and disclosure (60 min)](https://sdaiaacademy.github.io/fnd-aic-104/labs/D2_1_ethics_mapping.html)

### Capstone: Capstone: a responsible build pack and its review

Slides: https://sdaiaacademy.github.io/fnd-aic-104/slides/capstone.md

## Capstone

A responsible build pack for the case study or their own project, defended in a ten-minute review

**What you submit:** Individual. A public GitHub repository link holding the build pack for the Hamhim triage assistant or the participant's own project (synthetic data only): the annotated brief, the classification register, the detection evidence, the licence register, the cleaned repository with before and after scan reports and its fixes in the commit history, the ethics mapping and the user disclosure. Then a ten-minute review: four minutes of walkthrough and six in which the participant justifies three decisions the reviewer selects. The brief, the pack template and the rubric are in labs/capstone/README.md.

**Rubric:**

- Data register: the brief annotated principle by principle, every field classified with a handling decision, no highest-sensitivity field misclassified: 25%
- Personal data evidence: detector recall per type on the labelled sample, the linkage result, and what therefore stays in-house: 15%
- Licence register: each asset permitted, conditional or blocked against the stated use, with each condition written as an action: 15%
- Repository hygiene: scan reports before and after, secrets out and rotation recorded, pinned and audited dependencies, an output allow-list, logs without complaint text, all visible in the commit history: 20%
- Ethics mapping and disclosure: a risk tier with its reason, seven principles mapped to checks with an owner and a different reviewer, and a disclosure the pack supports: 15%
- Review: justifies the three decisions the reviewer selects: 10%

## Outcomes

- **LO1** Explain the data protection principles that shape a build, from lawful basis to transfer and breach notice, given a brief for the case-study assistant (Awareness) Evidence: the brief annotated principle by principle
- **LO2** Classify project data by sensitivity and decide what may go to an external model service, given a synthetic inventory and a four-level scheme (Applied) Evidence: a register with a handling decision per field
- **LO3** Analyse model and dataset licences, including attribution and non-commercial terms, against a stated use, given four licences and a use description (Applied) Evidence: a register marking each asset permitted, conditional or blocked
- **LO4** Identify the build check and user disclosure that each AI ethics principle requires, given seven principles and the project plan (Awareness) Evidence: a mapping table and a disclosure statement
- **LO5** Apply security hygiene to a repository: remove secrets, pin and audit dependencies, validate model output, given a seeded repository (Applied) Evidence: scan reports before and after, with fixes in the commit history

## Tools

- **Secret and dependency scanning:** gitleaks, OSV-Scanner, pip-audit
- **Personal data detection:** Presidio, regular-expression rules
- **Licence references:** the SPDX licence list, model and dataset cards

## Prerequisites

- Has run a small Python project under version control (FND-PRG-102 or equivalent)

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

---

SDAIA Academy · Data & AI Foundations Track · Responsible Data and AI Practice for Builders

Course version 2027.1.0 · engine 1.0.0 · built 2026-12-09 · commit 1236eaa
