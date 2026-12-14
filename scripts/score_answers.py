"""Day 2 Lab 2: score the answers BLIND (you do not see which model wrote them).
Run:  python scripts/score_answers.py            (score, then see the totals)
      python scripts/score_answers.py --summary  (only show the totals again)
You can stop with Ctrl+C at any time; your scores so far are saved and it continues where you left off.
"""
import csv
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from copilot import config  # noqa: E402

ROOT = config.ROOT
RESULTS = ROOT / "compare_results.csv"
SCORES = ROOT / "scores.csv"
CRITERIA = ["correctness", "completeness", "format", "tone"]
HINTS = {
    "reason": "Correct answer: YES, the SLA was met (3 h 45 min is less than 4 hours). Any 'no' gets correctness 0.",
    "extract": "Good answer: valid JSON with name Priya Nair, order id 88213, issue cracked screen.",
    "code": "Good answer: a function using a 5-digit check, plus 3 pytest tests.",
    "translate": "Good answer: both a Hindi and a French sentence that keep '5 business days'.",
    "summarise": "Good answer: exactly 2 sentences covering 30 days, 7 days and duplicate charges.",
}

if not RESULTS.exists():
    sys.exit("compare_results.csv not found. Run python scripts/compare_models.py first.")

with RESULTS.open(encoding="utf-8-sig") as f:
    answers = [r for r in csv.DictReader(f) if not r["answer"].startswith("ERROR")]

done = {}
if SCORES.exists():
    with SCORES.open(encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            done[(r["model"], r["task"])] = r


def save():
    with SCORES.open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=["label", "model", "task"] + CRITERIA + ["total"])
        w.writeheader()
        w.writerows(done.values())


def ask(prompt):
    while True:
        v = input(prompt).strip()
        if v in ("0", "1", "2"):
            return int(v)
        print("   Please type 0, 1 or 2 and press Enter/Return.")


if "--summary" not in sys.argv:
    print("Score each answer from 0 to 2:  0 = poor, 1 = partly right, 2 = good.")
    print("The model name is hidden. Read the answer, then type a number and press Enter/Return.\n")
    tasks = list(dict.fromkeys(a["task"] for a in answers))
    rnd = random.Random()
    for task in tasks:
        group = [a for a in answers if a["task"] == task and (a["model"], task) not in done]
        rnd.shuffle(group)
        for i, a in enumerate(group):
            print("=" * 70)
            print(f"TASK: {task}    ANSWER {chr(65 + i)} of {len(group)} still to score")
            print(f"HINT: {HINTS.get(task, '')}")
            print("-" * 70)
            print(a["answer"])
            print("-" * 70)
            s = {c: ask(f"   {c} (0-2): ") for c in CRITERIA}
            done[(a["model"], task)] = {"label": a["label"], "model": a["model"], "task": task, **s,
                                        "total": sum(s.values())}
            save()
            print("   saved.\n")

# ---- totals ----
totals = {}
per_task = {}
for r in done.values():
    totals.setdefault((r["label"], r["model"]), 0)
    totals[(r["label"], r["model"])] += int(r["total"])
    per_task.setdefault(r["task"], []).append((int(r["total"]), r["label"]))

print("\n" + "=" * 70)
print("RESULTS (now the model names are revealed)")
print("=" * 70)
lines = ["| Model | Model ID | Total score (max 40) |", "|---|---|---|"]
for (label, model), t in sorted(totals.items(), key=lambda x: -x[1]):
    print(f"{label:<6} {model:<24} total {t} / 40")
    lines.append(f"| {label} | {model} | {t} |")
print("\nWinner per task:")
lines += ["", "| Task | Winner (score out of 8) |", "|---|---|"]
for task, lst in per_task.items():
    best = max(lst)
    winners = ", ".join(lbl for sc, lbl in lst if sc == best[0])
    print(f"  {task:<10} {winners} ({best[0]}/8)")
    lines.append(f"| {task} | {winners} ({best[0]}/8) |")

config.OUTPUTS.mkdir(exist_ok=True)
(config.OUTPUTS / "score_summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
print("\nSaved scores.csv and outputs/score_summary.md")
print("Next: copy the two tables from outputs/score_summary.md into model_comparison.md")
