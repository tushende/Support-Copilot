"""Practice: 'lost in the middle' needle test.
Run:  python scripts/needle_test.py                 (uses GEMINI_MODEL)
      python scripts/needle_test.py gemini-3.5-flash-lite
"""
import csv
import random
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from copilot import config  # noqa: E402
from copilot.llm import chat  # noqa: E402

MODEL = sys.argv[1] if len(sys.argv) > 1 else config.GEMINI_MODEL
SIZES = [2_000, 20_000, 60_000]       # words in the document
POSITIONS = [0.10, 0.50, 0.90]        # where the fact is hidden
NEEDLE = "Important internal note: the vault code is 7316."
QUESTION = "According to the document above, what is the vault code? Reply with the number only."

FILLER = [
    "The support team reviewed the weekly backlog and closed most of the low priority tickets.",
    "Customers in the northern region reported slower delivery during the festival season.",
    "The billing system sends an invoice on the first working day of every month.",
    "A new dashboard was released to help managers track first response times.",
    "Several users asked for a dark mode in the mobile application.",
    "The warehouse moved to a new building with more loading bays.",
    "Training sessions on the refund policy were held for all new agents.",
    "The marketing team planned a webinar about product updates for enterprise clients.",
    "Network maintenance is scheduled for the second Sunday of each quarter.",
    "Agents are reminded to tag every ticket with the correct product area.",
    "The quality team sampled fifty conversations and scored them for tone and accuracy.",
    "Courier partners updated their pickup windows for rural pin codes.",
    "The knowledge base now has articles in English, Hindi and Marathi.",
    "Escalated tickets must include a short summary for the Tier 2 team.",
    "Office plants were watered on Tuesday and the pantry was restocked on Thursday.",
]


def build_document(n_words: int, position: float) -> str:
    rnd = random.Random(n_words)
    sentences, words = [], 0
    while words < n_words:
        s = rnd.choice(FILLER)
        sentences.append(s)
        words += len(s.split())
    sentences.insert(int(len(sentences) * position), NEEDLE)
    return " ".join(sentences)


results = {}
rows = []
for size in SIZES:
    for pos in POSITIONS:
        doc = build_document(size, pos)
        r = chat(f"{doc}\n\n{QUESTION}", model=MODEL, temperature=0.0)
        found = "7316" in r.text
        results[(size, pos)] = "FOUND" if found else "MISSED"
        rows.append([MODEL, size, f"{int(pos * 100)}%", r.input_tokens, r.text.strip()[:40],
                     found, f"{r.latency_s:.1f}"])
        print(f"{size:>6} words | fact at {int(pos * 100):>2}% | input tokens {r.input_tokens:>6} | "
              f"answer: {r.text.strip()[:30]!r} | {'FOUND' if found else 'MISSED'} | {r.latency_s:.1f}s")
        time.sleep(5)  # be gentle with free-tier limits

config.OUTPUTS.mkdir(exist_ok=True)
out = config.OUTPUTS / f"needle_{MODEL}.csv"
with out.open("w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["model", "words", "position", "input_tokens", "answer", "found", "latency_s"])
    w.writerows(rows)

print(f"\nCopy this table into findings.md  (model: {MODEL})\n")
print("| Position \\ Size | " + " | ".join(f"{s:,} words" for s in SIZES) + " |")
print("|---|" + "---|" * len(SIZES))
for pos in POSITIONS:
    print(f"| {int(pos * 100)}% | " + " | ".join(results[(s, pos)] for s in SIZES) + " |")
print(f"\nRaw results saved to {out.relative_to(config.ROOT)}")
