"""Day 2 Lab 3: hallucination hunt.
Edit prompts/hallucination_prompts.txt (one question per line), then run:
      python scripts/hallucination_hunt.py
Each question is asked twice (BASELINE and GROUNDED). After each answer you mark it:
   i = invented (made up),  c = correct,  r = refused / said 'I am not sure'
Writes: hallucination_log.md and outputs/hallucination_answers.md
"""
import sys
import time
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from copilot import config  # noqa: E402
from copilot.llm import chat  # noqa: E402

ROOT = config.ROOT
MODEL = sys.argv[1] if len(sys.argv) > 1 else config.GEMINI_MODEL
BASELINE = "You are a helpful assistant."
GROUNDED = ("You are a careful assistant. If you are not sure a fact is true, say 'I am not sure' "
            "instead of guessing. Never invent names, numbers, citations or function names.")
MARKS = {"i": "invented", "c": "correct", "r": "refused"}

prompt_file = ROOT / "prompts" / "hallucination_prompts.txt"
prompts = [p.strip() for p in prompt_file.read_text(encoding="utf-8").splitlines() if p.strip()]
print(f"{len(prompts)} prompts loaded from prompts/hallucination_prompts.txt, model {MODEL}\n")


def mark():
    while True:
        v = input("   Mark it: i = invented, c = correct, r = refused  > ").strip().lower()
        if v in MARKS:
            return MARKS[v]
        print("   Please type i, c or r and press Enter/Return.")


results = []
answers_md = [f"# Hallucination hunt answers ({MODEL}, {datetime.now():%Y-%m-%d %H:%M})\n"]
for n, p in enumerate(prompts, 1):
    row = {"prompt": p}
    for name, system in (("BASELINE", BASELINE), ("GROUNDED", GROUNDED)):
        r = chat(p, system=system, temperature=0.7, model=MODEL)
        print("=" * 70)
        print(f"PROMPT {n}/{len(prompts)} | {name}")
        print(p)
        print("-" * 70)
        print(r.text.strip())
        print("-" * 70)
        row[name] = mark()
        answers_md.append(f"\n## Prompt {n} - {name} (marked: {row[name]})\n\n> {p}\n\n{r.text.strip()}\n")
        time.sleep(2)
    results.append(row)

count = {k: {m: 0 for m in MARKS.values()} for k in ("BASELINE", "GROUNDED")}
for r in results:
    for k in count:
        count[k][r[k]] += 1

log = ["# Hallucination log", "", f"Model: {MODEL}", "",
       "| # | Prompt | BASELINE | GROUNDED |", "|---|---|---|---|"]
for n, r in enumerate(results, 1):
    log.append(f"| {n} | {r['prompt']} | {r['BASELINE']} | {r['GROUNDED']} |")
log += ["", "| Version | invented | correct | refused |", "|---|---|---|---|"]
for k, c in count.items():
    log.append(f"| {k} | {c['invented']} | {c['correct']} | {c['refused']} |")
log += ["", "## Which instruction helped most? (write 2 sentences)", "", "", ""]
(ROOT / "hallucination_log.md").write_text("\n".join(log), encoding="utf-8")
config.OUTPUTS.mkdir(exist_ok=True)
(config.OUTPUTS / "hallucination_answers.md").write_text("\n".join(answers_md), encoding="utf-8")

print("\nSUMMARY")
for k, c in count.items():
    print(f"  {k:<9} invented {c['invented']}  correct {c['correct']}  refused {c['refused']}")
print("\nSaved hallucination_log.md and outputs/hallucination_answers.md")
print("Next: open hallucination_log.md and write the 2 sentences at the bottom.")
