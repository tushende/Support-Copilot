"""Day 3 Lab 1: compare each WEAK prompt with your STRONG version.
Edit prompts/day3_prompts.md first, then run:  python scripts/ab_prompts.py
After each pair you choose which answer is better and say what changed.
Writes: before_after.md and outputs/ab_answers.md
"""
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from copilot import config  # noqa: E402
from copilot.llm import chat  # noqa: E402

ROOT = config.ROOT
PLACEHOLDER = "WRITE YOUR STRONG PROMPT HERE"
text = (ROOT / "prompts" / "day3_prompts.md").read_text(encoding="utf-8")

tasks = []
for block in re.split(r"^## ", text, flags=re.M)[1:]:
    title = block.splitlines()[0].strip()
    weak = re.search(r"### WEAK\s*\n(.*?)(?=\n### |\Z)", block, re.S)
    strong = re.search(r"### STRONG\s*\n(.*?)(?=\n## |\n### |\Z)", block, re.S)
    if weak and strong:
        tasks.append((title, weak.group(1).strip(), strong.group(1).strip()))


def words(s):
    return len(s.split())


def ask(prompt, allowed):
    while True:
        v = input(prompt).strip().lower()
        if v in allowed:
            return v
        print(f"   Please type one of: {', '.join(allowed)}")


rows, md = [], ["# A/B answers: weak vs strong prompts\n"]
for title, weak, strong in tasks:
    if PLACEHOLDER in strong or not strong:
        print(f"\nSKIPPED {title}: write your STRONG prompt in prompts/day3_prompts.md first.")
        continue
    answers = {}
    for name, p in (("WEAK", weak), ("STRONG", strong)):
        r = chat(p, temperature=0.3)
        answers[name] = r.text.strip()
        print("=" * 70)
        print(f"{title} | {name} prompt ({words(p)} words) -> answer {words(answers[name])} words")
        print("-" * 70)
        print(answers[name])
        md.append(f"\n## {title} - {name}\n\n**Prompt:**\n\n{p}\n\n**Answer:**\n\n{answers[name]}\n")
        time.sleep(2)
    print("-" * 70)
    better = ask("   Which answer is better?  w = weak, s = strong, e = equal  > ", ["w", "s", "e"])
    change = input("   In a few words, what changed? (length, accuracy, format, usefulness)  > ").strip()
    rows.append((title, words(answers["WEAK"]), words(answers["STRONG"]),
                 {"w": "weak", "s": "strong", "e": "equal"}[better], change or "-"))
    print()

if rows:
    table = ["# Before/after table (Day 3 Lab 1)", "",
             "| Task | Weak answer (words) | Strong answer (words) | Better | What changed |", "|---|---|---|---|---|"]
    table += [f"| {t} | {a} | {b} | {c} | {d} |" for t, a, b, c, d in rows]
    strong_wins = sum(1 for r in rows if r[3] == "strong")
    table += ["", f"Strong prompt won {strong_wins} of {len(rows)} tasks.", "",
              "## My best pair and why (2 sentences)", "", ""]
    (ROOT / "before_after.md").write_text("\n".join(table), encoding="utf-8")
    config.OUTPUTS.mkdir(exist_ok=True)
    (config.OUTPUTS / "ab_answers.md").write_text("\n".join(md), encoding="utf-8")
    print(f"Strong prompt won {strong_wins} of {len(rows)} tasks.")
    print("Saved before_after.md and outputs/ab_answers.md")
else:
    print("\nNothing to compare yet: write at least one STRONG prompt in prompts/day3_prompts.md.")
