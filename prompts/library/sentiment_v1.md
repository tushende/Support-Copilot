# Prompt: sentiment_v1

## Purpose
Tag the customer's mood so angry customers get a careful reply and a faster response.

## Prompt text
Classify the customer's mood in the message between triple quotes.
Labels: angry, unhappy, neutral, happy.
angry = strong words, threats or capitals; unhappy = disappointed but calm.
Return ONLY JSON: {"mood": "...", "evidence": "the 2 to 6 words that show it"}
"""{input}"""

## Inputs
input: a customer message.

## Output format
JSON with two keys, mood and evidence.

## Test 1
Input: THIS IS THE THIRD TIME!!! Fix it today or I cancel.
Expected: {"mood": "angry", ...}

## Test 2
Input: The delivery was late again, a bit disappointing.
Expected: {"mood": "unhappy", ...}

## Test 3
Input: Thanks, the replacement arrived and works great.
Expected: {"mood": "happy", ...}
