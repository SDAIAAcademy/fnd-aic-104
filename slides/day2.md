---
course: "Responsible Data and AI Practice for Builders"
code: "FND-AIC-104"
version: "2027.1.0"
deck: "day2"
day: 2
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fnd-aic-104/slides/day2.html"
---

# Responsible Data and AI Practice for Builders

## Day 2: Principles as checks

Half a day: seven principles become build checks and a disclosure, then the scenario check

#### [day2#title] Principles as checks

*SDAIA Academy · Responsible Data and AI Practice for Builders*

Day 2: Half a day: seven principles become build checks and a disclosure, then the scenario check

Data & AI Foundations Track · 2 teaching days + capstone day · 1 session · 1 lab · FND-AIC-104

#### [day2#agenda] Principles as checks

*Today*

- **Session 1 · Ethics principles as build checks**: Seven principles, a risk tier that sets the depth, a subgroup test, the user disclosure and a named owner with a different reviewer

#### [day2#pack-so-far] Four parts are done; today adds the checks and the disclosure

*Where the build pack stands*

| Part | From | Status |
| --- | --- | --- |
| Annotated brief and classification register | Lab 1.1 | done |
| Recall table and linkage count | Lab 1.2 | done |
| Licence register | Lab 1.3 | done |
| Cleaned repository with reports before and after | Lab 1.4 | done |
| Ethics mapping and user disclosure | Lab 2.1 | today |

### Session 1: Ethics principles as build checks

#### [day2#s1] Ethics principles as build checks

*Session 1*

- Place a build on a risk tier and say what that tier asks
- Turn each of the seven principles into a check with evidence, an owner and a reviewer
- Write a user disclosure that every sentence of the build pack supports

#### [day2#seven-principles] Seven principles, each read as a question about this build

*SDAIA AI Ethics Principles*

| Principle | The question it puts to a build |
| --- | --- |
| Fairness | Does it work as well for every group it serves? |
| Privacy & Security | Does personal data go only where the register allows? |
| Humanity | Does a person keep the decision that matters to people? |
| Social & Environmental Benefits | Is the benefit worth what it costs others? |
| Reliability & Safety | Does it fail safely, and is failure noticed? |
| Transparency & Explainability | Can those affected know what it does and why? |
| Accountability & Responsibility | Who answers for each part, by name of role? |

#### [day2#risk-tiers] The risk level follows what the system decides about people

*The principles' four risk levels*

| Level | What it brings |
| --- | --- |
| Little or no risk | No restrictions; ethical compliance recommended |
| Limited risk | The ethics principles apply |
| High risk | Risk to basic rights: conformity assessments before and after, and the law |
| Unacceptable risk | Not allowed: social profiling, exploiting children, distorting behaviour |

- **A parallel example.** An HR assistant that drafts a reply to a leave request for a manager to send is not the same system as one that approves or refuses the leave itself. Same model, same data: the decision it takes moves the level.

#### [day2#principle-to-check] A check is something that can fail, and leaves evidence when it runs

*From a principle to a check*

1. **1 · Risk here** What could go wrong in this build
2. **2 · Check** A test with a pass line
3. **3 · Evidence** The file a reviewer opens

- **Not a check.** "The leave assistant treats all staff fairly."
- **A check.** "Missed urgent requests by language, within 10 points, on every release; the report kept with it."

#### [day2#subgroup-gap] Compare the share of urgent cases missed in each group

*The fairness check, worked on the HR example*

- **15.0%** Arabic: 6 of 40 urgent missed
- **4.0%** English: 2 of 50 urgent missed
- **11.0** points apart, limit 10

> **Overall accuracy hides it.** A good average can sit on top of one group that is served much worse.

#### [day2#owner-and-reviewer] Every check has an owner and a reviewer who is someone else

*Accountability in the table*

- The **owner** builds and runs the check
- The **reviewer** confirms it, and did not build it
- A failed check goes to both, not to the developer alone
- Use roles from the plan, never a person's name

- **In the HR example.** Owner: the developer. Reviewer: the HR quality lead. When the gap is 11 points, neither may wave it through alone.

#### [day2#disclosure-claims] Every sentence of a disclosure is a claim the pack must prove

*The user disclosure*

| Heading | A sentence in the HR example | The pack line that proves it |
| --- | --- | --- |
| What the assistant does | It drafts a reply to your request. | The design: draft only |
| Who decides | Your manager approves every reply. | The code path: no send without approval |
| Where your data goes | Your request stays on the company's systems. | The register: in-house |
| How to reach a person | Ask HR to review any reply. | The process: a named role |

#### [day2#check-ethics] Which row is a build check?

*Checkpoint*

**Question:** A team maps Transparency & Explainability for a store-locator chatbot. Which row turns it into a check?

- A. A line in the policy: "We are open about our use of AI"
- B. A workshop on explainable AI for every developer on the team
- C. A release test that fails unless the first reply says it is automated
- D. The model asked to add a short explanation of its reasoning to every answer

#### [day2#lab-2-1] Ethics mapping and disclosure

Lab 2.1 · 60 min

Map the seven principles to checks, measure the pilot's subgroup gap and draft the user disclosure

[D2_1_ethics_mapping.html](https://sdaiaacademy.github.io/fnd-aic-104/labs/D2_1_ethics_mapping.html)

- [ ] Read the project plan and choose the risk tier with one reason (8 min)
- [ ] Map the seven principles to a build check, its evidence and an owner (18 min)
- [ ] Run the subgroup check on the pilot log and record the gap (10 min)
- [ ] Name a reviewer for each check who is not its owner (6 min)
- [ ] Draft the user disclosure and check every sentence against the pack (18 min)
- [ ] ✱ Stretch: Write the disclosure in Arabic as well and compare the two

#### [day2#debrief-2-1] The pilot fails Hamhim's fairness rule, so the release waits

*Debrief · Lab 2.1*

- **34.1%** Arabic urgent missed, 14 of 41
- **5.9%** English urgent missed, 2 of 34
- **28.3** points apart, limit 10

Overall accuracy is 0.82, above the plan's 0.80: the average passes and the rule does not.

#### [day2#scenario-check] The scenario check: 60 minutes, on paper, AI-off

*Assessment · 30% of the course*

- Short scenarios on handling decisions, on all five outcomes
- No devices; the handling rules are printed with the paper
- Reasons count: write one line for each decision

> **Supervised.** The trainer keeps the papers; no item leaves the room.

#### [day2#capstone-brief] Assemble the pack this week, defend it in ten minutes

*Capstone · 70% of the course*

- **Follow-up, 40 min.** Put the five parts in a public GitHub repository with `PACK.md`, and scan it before you push.
- **Review, 10 min.** Four minutes of walkthrough, six to justify three decisions the reviewer selects.
- **To pass.** 70% overall, and no highest-sensitivity field misclassified.

#### [day2#wrap-up] Principles become work when they can fail

*Day 2 · Three things to keep*

- **A check can fail.** Each principle gets a test with a pass line and a file as evidence.
- **Two roles per check.** The owner builds it; someone else signs it off.
- **Disclose only what is true.** Every sentence is backed by a line of the pack.

#### [day2#next] DEV-SEC-201 and DEV-SEC-303 go deeper

*After this course*

- The review is held in the week after
- Book your ten minutes with your trainer
- Bring the repository link; nothing else
