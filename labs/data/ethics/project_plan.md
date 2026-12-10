# Project plan: the complaint-triage assistant (Hamhim Optics Company, fictional)

**Purpose.** Suggest a category and an urgent flag for each complaint, and draft the
acknowledgement, so that complaints officers answer faster. Urgent complaints (privacy, and
symptoms such as dizziness after new lenses) go to the top of the queue.

**Who is affected.** Customers who complain, in Arabic (about six in ten) or English;
complaints officers; the data protection officer, who receives every privacy complaint.

**What the assistant may do.** Suggest a category and an urgent flag. Draft a reply.
**What it may not do.** Send anything to a customer, refuse a refund, close a complaint or
decide compensation. An officer approves every reply and can change every suggestion.

**Models.** An in-house classifier (asset A) and an in-house generative model (asset D). Nothing
leaves Hamhim's environment.

**Pilot.** Four weeks, 400 complaints, officers marking each suggestion right or wrong.
`pilot_log.csv` holds the result: the category and urgent flag an officer confirmed (gold) and
what the assistant suggested (predicted). The log is synthetic.

**Roles.** Product owner (the complaints lead), developer, data protection officer, quality
reviewer from the customer service team, security officer.

**Acceptance (Hamhim's own rule).** Overall category accuracy of at least 0.80 on the pilot, and
no language group whose share of urgent complaints missed is more than 10 percentage points
above the other's.
