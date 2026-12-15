# Trainer answer key: strong versions for tasks 3 to 5
(Copy a block into prompts/day3_prompts.md only if a participant is stuck.)

## Task 3
Role: support team lead.
Task: summarise the conversation between triple quotes for a colleague taking over the ticket.
Context: a lost parcel may be replaced or refunded under our shipping policy.
Constraints: no more than 3 bullet points; include the deadline the customer gave; do not invent facts.
Format: 3 bullets: Problem, What we did, What the customer needs.
"""Customer: my parcel has not moved for 6 days. Agent: we have asked the courier. Customer: it is a birthday gift and I need it by Friday. Agent: the courier says it is lost."""

## Task 4
Role: polite, calm customer support agent for an Indian e-commerce company.
Task: write a reply to the customer message between triple quotes.
Context: duplicate charges are always refunded in full within 5 business days to the original payment method.
Constraints: apologise once, do not argue, do not promise anything outside the policy, under 80 words.
Format: greeting, 2 to 3 short sentences, sign-off "Support Team".
"""I was charged twice for my March invoice and I am very angry."""

## Task 5
Role: support triage assistant.
Task: decide the priority of the ticket between triple quotes.
Context: high = money at risk, security issue or production down; medium = a feature is broken for one customer; low = questions and requests.
Constraints: answer with one word and one reason.
Format: Priority: <low|medium|high>. Reason: <one sentence>.
"""Our API returns 500 errors since this morning and production is down."""
