"""Day 2 Lab 1: run the same 5 tasks on 3 Gemini models.
Run:  python scripts/compare_models.py
Writes: compare_results.csv (opens in Excel/Numbers) and outputs/compare_answers.md (easy to read).
"""
import csv
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from copilot import config  # noqa: E402
from copilot.llm import chat  # noqa: E402

# (label, model id) - all three are on the free tier. Change the IDs in .env, not here.
MODELS = [
    ("main", config.GEMINI_MODEL),       # gemini-3.8-flash
    ("small", config.GEMINI_MODEL_2),    # gemini-3.5-flash-lite
    ("older", config.GEMINI_MODEL_3),    # gemini-3.1-flash-lite
]

TASKS = {
    "summarise": ("Summarise in 2 sentences: Customers on annual plans can request a refund within 30 days of "
                  "purchase. Monthly plans can be refunded only within 7 days. Duplicate charges are always "
                  "refunded in full within 5 business days."),
    "extract": ("Extract customer name, order id and issue as JSON from: "
                "'Hi, this is Priya Nair, order 88213 arrived with a cracked screen.'"),
    "reason": ("A ticket was opened at 10:00 with a 4 hour first-response SLA. Support replied at 13:45. "
               "Was the SLA met? Explain in one sentence."),
    "code": ("Write a Python function is_valid_order_id(s) that returns True for strings of exactly 5 digits. "
             "Include 3 pytest tests."),
    "translate": "Translate to Hindi and to French: 'Your refund will be processed within 5 business days.'",
}

ROOT = config.ROOT
rows = []
for label, model in MODELS:
    for task, prompt in TASKS.items():
        try:
            r = chat(prompt, model=model, temperature=0.0)
            row = [label, model, task, f"{r.latency_s:.2f}", r.input_tokens, r.output_tokens,
                   r.thinking_tokens, r.text.strip()]
            print(f"{label:<6} {model:<24} {task:<10} done  ({r.latency_s:.1f}s, {r.output_tokens} output tokens)")
        except Exception as e:  # noqa: BLE001 - one bad model must not stop the lab
            row = [label, model, task, "", "", "", "", f"ERROR: {e}"]
            print(f"{label:<6} {model:<24} {task:<10} ERROR: {str(e)[:80]}")
        rows.append(row)
        time.sleep(2)  # stay inside free-tier limits

# utf-8-sig so Excel shows Hindi correctly
with (ROOT / "compare_results.csv").open("w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["label", "model", "task", "latency_s", "in_tok", "out_tok", "thinking_tok", "answer"])
    w.writerows(rows)

config.OUTPUTS.mkdir(exist_ok=True)
with (config.OUTPUTS / "compare_answers.md").open("w", encoding="utf-8") as f:
    f.write("# Model comparison: all answers\n")
    for task in TASKS:
        f.write(f"\n## Task: {task}\n\n> {TASKS[task]}\n")
        for row in rows:
            if row[2] == task:
                f.write(f"\n### {row[0]} ({row[1]}): {row[3]}s, {row[5]} output tokens\n\n{row[7]}\n")

errors = sum(1 for r in rows if str(r[7]).startswith("ERROR"))
print(f"\nSaved {len(rows)} rows to compare_results.csv and outputs/compare_answers.md")
if errors:
    print(f"WARNING: {errors} calls failed. Run python scripts/check_env.py and fix the model IDs in .env.")
print("Next step: python scripts/score_answers.py")
