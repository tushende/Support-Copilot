# Prompt technique cheat sheet (Day 3)

| Technique | What you write | Use it when | Skip it when |
|---|---|---|---|
| Role | "You are a support triage assistant for ..." | Always: sets vocabulary and priorities | Never skip |
| Context | Policies, facts, glossary the model cannot know | The answer depends on our rules or data | General knowledge questions |
| Delimiters | Put data between """triple quotes""" or <ticket> tags | Any customer text or document goes into the prompt | Never skip with outside text |
| Constraints | Length, tone, what NOT to do | Output goes to customers or other systems | - |
| Output format | Exact shape: JSON keys, bullets, 3 sentences | A program reads the answer | Free brainstorming |
| Zero-shot | Instructions only | Easy, common tasks | Labels with subtle rules |
| Few-shot | 3 to 10 worked examples before the input | Classification, extraction, house style | Very long examples blow the budget |
| Chain-of-thought | "Work it out step by step" | Multi-step maths, logic, planning | Simple lookup or classification |
| Self-consistency | Ask 5 times, take the majority answer | High-stakes answers with one right result | Cost or speed matters most |

Rules of prompt engineering
1. Version prompts like code (triage_v1, triage_v2).
2. Test on a labelled set, never on one example.
3. Change one thing at a time and re-measure.
