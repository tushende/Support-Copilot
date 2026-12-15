"""Day 3 Lab 2 (demo): role/context, chain-of-thought, self-consistency.
Run:  python scripts/technique_demo.py          (all three demos)
      python scripts/technique_demo.py role     (only one: role, cot or vote)
"""
import re
import sys
import time
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from copilot.llm import chat  # noqa: E402

which = sys.argv[1] if len(sys.argv) > 1 else "all"


def show(title, r):
    print(f"\n--- {title}  ({r.output_tokens} output + {r.thinking_tokens} thinking tokens, {r.latency_s:.1f}s)")
    print(r.text.strip())


if which in ("all", "role"):
    print("\n" + "=" * 70 + "\nDEMO 1: ROLE AND CONTEXT\n" + "=" * 70)
    q = "A customer asks: can I get my money back?"
    show("No role, no context", chat(q, temperature=0.3))
    time.sleep(2)
    show("With role and context", chat(
        f'"""{q}"""',
        system=("You are a support agent for an Indian e-commerce company. Use ONLY this policy: annual plans "
                "refundable within 30 days, monthly plans within 7 days, duplicate charges refunded in 5 business "
                "days. The customer's message is between triple quotes. Answer in under 50 words."),
        temperature=0.3))
    time.sleep(2)

PUZZLE = ("A ticket was opened at 16:30 on Friday. The SLA is 8 business hours. Business hours are 09:00 to 18:00, "
          "Monday to Friday. By what day and time must it be resolved?")
if which in ("all", "cot"):
    print("\n" + "=" * 70 + "\nDEMO 2: CHAIN-OF-THOUGHT (correct answer: Monday 15:30)\n" + "=" * 70)
    show("Answer only, no thinking",
         chat(PUZZLE + " Reply with the day and time only.", temperature=0.0, thinking="minimal"))
    time.sleep(2)
    show("Step by step", chat(PUZZLE + " Work it out step by step, then give the final answer on the last line.",
                              temperature=0.0, thinking="minimal"))
    time.sleep(2)

if which in ("all", "vote"):
    print("\n" + "=" * 70 + "\nDEMO 3: SELF-CONSISTENCY (5 answers, majority vote)\n" + "=" * 70)
    votes = []
    for i in range(5):
        r = chat(PUZZLE + " Think briefly, then end with: FINAL: <day> <HH:MM>", temperature=1.0, thinking="minimal")
        m = re.search(r"FINAL:\s*([A-Za-z]+)\s*(\d{1,2}:\d{2})", r.text)
        ans = f"{m.group(1).capitalize()} {m.group(2)}" if m else "unclear"
        votes.append(ans)
        print(f"  sample {i + 1}: {ans}")
        time.sleep(2)
    print(f"\n  Majority answer: {Counter(votes).most_common(1)[0][0]}   (votes: {dict(Counter(votes))})")
