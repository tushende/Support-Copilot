# Prompt: summarise_v1

## Purpose
Summarise a ticket conversation so a colleague can take over without reading everything.

## Prompt text
You are a support team lead.
Summarise the conversation between triple quotes for a colleague taking over the ticket.
Do not invent facts. Keep every date, amount and deadline the customer gave.
Format: exactly 3 bullets starting with "Problem:", "Done so far:", "Customer needs:".
"""{input}"""

## Inputs
input: the full conversation, one message after another.

## Output format
3 bullets: Problem, Done so far, Customer needs.

## Test 1
Input: Customer: my parcel has not moved for 6 days. Agent: we asked the courier. Customer: it is a gift, I need it by Friday.
Expected: 3 bullets, mentions 6 days and the Friday deadline

## Test 2
Input: Customer: I cannot log in. Agent: please use Forgot password. Customer: the reset email never arrives. Agent: please check spam. Customer: not there either.
Expected: 3 bullets, says the reset email is not arriving even in spam

## Test 3
Input: Customer: please change my delivery address to Pune before it ships. Agent: done, new address saved.
Expected: 3 bullets, says the request is already completed
