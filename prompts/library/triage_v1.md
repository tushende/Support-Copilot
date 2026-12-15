# Prompt: triage_v1

## Purpose
Classify a support ticket into a category and a priority so it reaches the right team fast.

## Prompt text
You are a support triage assistant for an Indian e-commerce company.
Classify the ticket between triple quotes.
Categories: billing, technical, account, shipping, other.
Priority: high = money at risk, security issue or production down; medium = something is broken for one customer; low = questions and requests.
Return ONLY JSON: {"category": "...", "priority": "..."}
"""{input}"""

## Inputs
input: the ticket text written by the customer.

## Output format
JSON with two keys, category and priority.

## Test 1
Input: I was charged twice this month, please refund one payment.
Expected: billing, high

## Test 2
Input: How do I download last year's invoices?
Expected: billing, low

## Test 3
Input: The mobile app crashes when I open my order history.
Expected: technical, medium
