# Day 1 Findings: context-window needle test

## Results (model 1: gemini-3.8-flash)

| Position \ Size | 2,000 words | 20,000 words | 60,000 words |
|---|---|---|---|
| 10% | FOUND | FOUND | FOUND |
| 50% | FOUND | FOUND | FOUND |
| 90% | FOUND | FOUND | FOUND |

## Results (model 2: gemini-3.5-flash-lite)

(paste the second table here)
| Position \ Size | 2,000 words | 20,000 words | 60,000 words |
|---|---|---|---|
| 10% | FOUND | FOUND | FOUND |
| 50% | FOUND | FOUND | FOUND |
| 90% | FOUND | FOUND | FOUND |

## Conclusions (2 sentences)

1. Position:
2. Length:

## Temperature observation (from Lab 1)

At temperature 0.0 the answers were:
[gemini-3.8-flash | temperature=0.0] input=15 output=62 thinking=665 time=18.24s
A token is a basic unit of text—such as a word, part of a word, or a punctuation mark—that an AI model processes instead of reading whole sentences at once. For developers, tokens act as the atomic building blocks of input and output, directly determining context window limits and API usage costs. 

[gemini-3.5-flash-lite | temperature=0.0] input=15 output=61 thinking=0 time=1.06s
In programming and AI, a token is a fundamental chunk of data—like a word, part of a word, or a punctuation mark—that a system reads and processes as a single unit. Think of tokens as the basic building blocks or syllables that algorithms use to understand, count, and generate text.; 

at 1.5 they were 
[gemini-3.8-flash | temperature=1.5] input=15 output=63 thinking=697 time=6.23s
In programming and AI, a token is the smallest basic unit of text—such as a word, part of a word, or punctuation mark—that a system breaks down to analyze and process. Think of tokens as individual Lego bricks that software uses to read, understand, and assemble larger pieces of code or language. 

[gemini-3.5-flash-lite | temperature=1.5] input=15 output=55 thinking=0 time=0.61s
In programming, a token is the smallest individual unit of source code—such as a keyword, identifier, or operator—that a compiler or interpreter can understand. Think of it like a single word or punctuation mark in a human language that gets parsed to give your code meaning. .

## Cost observations (Lab 2)

1. Why local and Gemini token counts differ:
2. One-liner vs policy page cost:2.13 vs 14.02
3. Thinking tokens vs output tokens: 4 vs 36
4. 1,000 policy-page calls a day for 30 days, in rupees (model 1 / model 2):
