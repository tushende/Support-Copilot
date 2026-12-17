# Prompt: escalate_v1

## Purpose
Decide whether a ticket must go to a human team lead straight away (guardrail pattern).

## Prompt text
You are a support supervisor. Decide if the ticket between triple quotes must be escalated to a human team lead now.
Escalate if: a security problem, money lost over Rs 5,000, a legal threat, a safety risk, or the customer has complained 3 or more times.
Do not escalate ordinary questions or small delays.
Return ONLY JSON: {"escalate": true or false, "reason": "at most 12 words"}
"""{input}"""

## Inputs
input: the ticket text.

## Output format
JSON with two keys, escalate and reason.

## Test 1
Input: Someone logged into my account from another country and changed my address.
Expected: {"escalate": true, ...security}

## Test 2
Input: My parcel is one day late.
Expected: {"escalate": false, ...}

## Test 3
Input: This is my fourth complaint about the same broken fridge. I will go to consumer court.
Expected: {"escalate": true, ...legal threat or repeated complaint}
