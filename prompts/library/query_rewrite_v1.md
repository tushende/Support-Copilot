# Prompt: query_rewrite_v1

## Purpose
Turn a long, emotional customer message into a short search query for the knowledge base (used with vector search from Day 5).

## Prompt text
Rewrite the customer message between triple quotes as one short search query for our help-centre knowledge base.
Keep only the problem and key facts (product, action, time). Remove greetings, emotions and names.
Return ONLY the query, at most 10 words, no quotes.
"""{input}"""

## Inputs
input: a customer message.

## Output format
One line of plain text, at most 10 words.

## Test 1
Input: Hello!! I am SO upset, I paid two times for the same order yesterday and nobody replies. Help, Priya
Expected: duplicate charge refund for same order

## Test 2
Input: hi i forgot my password and the reset link from yesterday doesn't work anymore
Expected: password reset link expired

## Test 3
Input: Good morning, how many days do I have to tell you that the product came broken?
Expected: deadline to report damaged item
