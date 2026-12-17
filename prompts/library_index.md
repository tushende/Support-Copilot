# Prompt library index

Made by scripts/library_check.py. Last result = passed tests in outputs/prompt_tests/.

| Prompt | Purpose | Tests | Last result | Check |
|---|---|---|---|---|
| escalate_v1 | Decide whether a ticket must go to a human team lead straight away (guardrail pattern). | 3 | - | OK |
| extract_v1 | Pull the order number, amount and refund request out of a customer message so the agent sees them at a glance. | 3 | - | OK |
| faq_answer_v1 | Answer a customer question using only our policy text, and admit when the policy does not cover it (grounding pattern). | 3 | - | OK |
| query_rewrite_v1 | Turn a long, emotional customer message into a short search query for the knowledge base (used with vector search from Day 5). | 3 | - | OK |
| reply_v1 | Draft a polite first reply to a customer, based only on our policies. A human agent checks it before sending. | 3 | 3/3 | OK |
| sentiment_v1 | Tag the customer's mood so angry customers get a careful reply and a faster response. | 3 | - | OK |
| summarise_v1 | Summarise a ticket conversation so a colleague can take over without reading everything. | 3 | 2/3 | OK |
| triage_v1 | Classify a support ticket into a category and a priority so it reaches the right team fast. | 3 | 3/3 | OK |
