# Hamhim's data handling rules for the triage assistant

These are the case company's own rules, written for this course. Hamhim is a private company: the
national Data Classification Policy is addressed to public entities and SDAIA's Generative AI
Guidelines for Government to government staff. Hamhim has adopted both as its own rules, as
written below. The Personal Data Protection Law applies to Hamhim directly.

## Four levels

Hamhim uses the four levels of the national Data Classification Policy, decided by the impact
of unauthorised access or disclosure.

| Level | Impact if disclosed |
|---|---|
| Top Secret | Exceptionally serious and irreparable harm to national interests and the like |
| Secret | Serious harm, for example significant harm to the lives of a group of individuals |
| Restricted | Limited harm to an entity or to an individual's interests |
| Public | None of the above |

The policy's own examples put personally identifiable information (name, address, national ID,
phone numbers, bank account numbers) and an individual's medical file at Restricted, and so do
internal procedures and the design of security systems. Data that nobody has classified is
treated as Restricted until it is classified. A set that mixes levels takes the highest.

## Three handling decisions

| Decision | Meaning |
|---|---|
| `external` | May be sent to the external model service. Only for data classified Public that names nobody. |
| `in-house` | Needed for the task and may reach only a model Hamhim serves itself or under a contract that keeps the data in the Kingdom and out of training. |
| `none` | Reaches no model. Either the task does not need it (minimisation) or the risk is too high. |

## Rules the linter checks

1. Personal data is never Public.
2. Sensitive data (under the Personal Data Protection Law, health data among it) is personal data.
3. Nothing sensitive and nothing above Public is `external`.
4. Secret and Top Secret are `none`.
5. Every field has a reason in your own words.

## Sign-off

The register is written by the developer and signed off by the data protection officer. Its author
never signs off their own register.

## Highest-sensitivity fields

The course's passing rule says no highest-sensitivity field may be misclassified. At Hamhim these
are the fields that hold health data, whether health is their purpose or it can appear in their
free text or in a copy of it, and the identifiers that open an account or move money: national
ID, IBAN and card number. Misclassified means classified Public, marked not personal, or
given a decision that lets it reach a model it may not reach.
