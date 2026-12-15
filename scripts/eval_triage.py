"""Day 3 Lab 3: measure triage accuracy on 20 labelled tickets.
Run:  python scripts/eval_triage.py zero    (no examples)
      python scripts/eval_triage.py few     (6 examples)
      python scripts/eval_triage.py few+    (6 examples + yours from prompts/triage_extra_examples.txt)
Writes: accuracy_sheet.md (one new line per run) and outputs/triage_misses_<mode>.md
"""
import json
import sys
import time
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from copilot import config  # noqa: E402
from copilot.llm import chat  # noqa: E402
from copilot.triage_prompts import SYSTEM, build_prompt  # noqa: E402

ROOT = config.ROOT
mode = sys.argv[1] if len(sys.argv) > 1 else "zero"
if mode not in ("zero", "few", "few+"):
    sys.exit("Mode must be zero, few or few+   e.g.  python scripts/eval_triage.py few")
data_file = ROOT / "data" / "tickets_labeled.json"
if not data_file.exists():
    sys.exit("data/tickets_labeled.json not found. Run: python scripts/make_sample_data.py")
tickets = json.loads(data_file.read_text(encoding="utf-8"))


def parse(text):
    t = text.strip().strip("`")
    if t.lower().startswith("json"):
        t = t[4:]
    start, end = t.find("{"), t.rfind("}")
    return json.loads(t[start:end + 1])


ok_cat = ok_pri = bad_json = 0
misses = []
print(f"mode={mode}: classifying {len(tickets)} tickets...\n")
for t in tickets:
    r = chat(build_prompt(t["text"], mode), system=SYSTEM, temperature=0.0, json_mode=True)
    try:
        out = parse(r.text)
    except (json.JSONDecodeError, ValueError):
        bad_json += 1
        print(f"  #{t['id']:>2} BAD JSON: {r.text.strip()[:60]!r}")
        misses.append((t, {"raw": r.text.strip()[:80]}))
        continue
    c = out.get("category") == t["category"]
    p = out.get("priority") == t["priority"]
    ok_cat += c
    ok_pri += p
    mark = "ok  " if (c and p) else "MISS"
    print(f"  #{t['id']:>2} {mark} got {out.get('category', '?'):<9} {out.get('priority', '?'):<6} "
          f"expected {t['category']:<9} {t['priority']:<6} | {t['text'][:40]}")
    if not (c and p):
        misses.append((t, out))
    time.sleep(1)

n = len(tickets)
print(f"\nmode={mode}  category={ok_cat}/{n}  priority={ok_pri}/{n}  bad_json={bad_json}")

sheet = ROOT / "accuracy_sheet.md"
if not sheet.exists():
    sheet.write_text("# Accuracy sheet (Day 3 Lab 3)\n\n"
                     "| Date and time | Mode | Category correct | Priority correct | Bad JSON |\n"
                     "|---|---|---|---|---|\n", encoding="utf-8")
with sheet.open("a", encoding="utf-8") as f:
    f.write(f"| {datetime.now():%Y-%m-%d %H:%M} | {mode} | {ok_cat}/{n} | {ok_pri}/{n} | {bad_json} |\n")

config.OUTPUTS.mkdir(exist_ok=True)
safe = mode.replace("+", "plus")
lines = [f"# Misses for mode={mode}", "", "| # | Ticket | Got | Expected | Why it failed (you write) |",
         "|---|---|---|---|---|"]
for t, out in misses:
    got = f"{out.get('category', '?')} / {out.get('priority', '?')}" if "raw" not in out else f"bad JSON: {out['raw']}"
    lines.append(f"| {t['id']} | {t['text']} | {got} | {t['category']} / {t['priority']} | |")
(config.OUTPUTS / f"triage_misses_{safe}.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
print(f"Added a line to accuracy_sheet.md and saved outputs/triage_misses_{safe}.md")
