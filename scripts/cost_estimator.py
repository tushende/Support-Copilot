"""Lab 2: token and cost estimator.  Run:  python scripts/cost_estimator.py"""
import csv
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from copilot import config  # noqa: E402
from copilot.llm import chat, count_tokens  # noqa: E402

# USD per 1 million tokens: (input, output). Output price INCLUDES thinking tokens.
# Check https://ai.google.dev/gemini-api/docs/pricing on the day and update these numbers.
PRICES = {
    "gemini-3.8-flash": (0.75, 3.75),       # paid tier until 31 Dec 2026 (doubles from 1 Jan 2027)
    "gemini-3.5-flash-lite": (0.30, 2.50),
}
USD_TO_INR = 90.0  # update to today's rate

POLICY = ("Annual plans can be refunded within 30 days of purchase. Monthly plans can be refunded "
          "only within 7 days. Duplicate charges are always refunded in full within 5 business days. "
          "Refunds go back to the original payment method. ") * 25
THREAD = "\n".join(
    f"From: {'customer' if i % 2 == 0 else 'agent'}\nMessage {i}: I still have not received my parcel, "
    f"tracking has not moved for several days and I need it before Friday." for i in range(40))

PROMPTS = [
    ("1 one-liner", "Say hello."),
    ("2 paragraph", "Summarise in 3 bullets: Our refund policy allows refunds within 30 days for annual "
                    "plans, 7 days for monthly plans, and duplicate charges are always refunded."),
    ("3 ticket", "Classify this ticket into billing, technical, account, shipping or other, and give a "
                 "priority: I was charged twice for my March invoice. Please refund the duplicate."),
    ("4 policy page", "Answer from this policy only: how long do I have to refund a monthly plan?\n\n" + POLICY),
    ("5 email thread", "Summarise this email thread in 3 lines and suggest the next reply:\n\n" + THREAD),
]


def local_estimate(text: str) -> int:
    try:
        import tiktoken
        return len(tiktoken.get_encoding("cl100k_base").encode(text))
    except Exception:  # noqa: BLE001 - tiktoken download blocked by proxy
        return len(text) // 4


rows = []
for name, prompt in PROMPTS:
    est = local_estimate(prompt)
    for model in (config.GEMINI_MODEL, config.GEMINI_MODEL_2):
        counted = count_tokens(prompt, model)
        r = chat(prompt, model=model)
        pin, pout = PRICES.get(model, (0.0, 0.0))
        billed_out = r.output_tokens + r.thinking_tokens
        cost = (r.input_tokens * pin + billed_out * pout) / 1_000_000
        row = [name, model, len(prompt), est, counted, r.input_tokens, r.output_tokens,
               r.thinking_tokens, f"{cost:.6f}", f"{cost * 1000:.4f}", f"{cost * 1000 * USD_TO_INR:.2f}",
               f"{r.latency_s:.2f}"]
        rows.append(row)
        print(row)
        time.sleep(2)  # stay under free-tier requests-per-minute

config.OUTPUTS.mkdir(exist_ok=True)
out = config.ROOT / "cost_table.csv"
with out.open("w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["prompt", "model", "chars", "tiktoken_estimate", "gemini_count_tokens", "api_input",
                "api_output", "api_thinking", "cost_usd", "cost_usd_per_1000_calls",
                "cost_inr_per_1000_calls", "latency_s"])
    w.writerows(rows)
print(f"\nSaved {len(rows)} rows to cost_table.csv")
print("Free-tier key: you paid nothing. The cost columns show what a paid production system would pay.")
if any(m not in PRICES for m in (config.GEMINI_MODEL, config.GEMINI_MODEL_2)):
    print("WARNING: one of your models is not in PRICES, so its cost shows 0. Add it.")
