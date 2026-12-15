"""Day 3 Lab 4: run a prompt from your prompt library on its 3 tests, then a partner's 'break it' test.
Run:  python scripts/test_prompt.py triage_v1
      python scripts/test_prompt.py reply_v1
      python scripts/test_prompt.py summarise_v1
The prompt file is prompts/library/<name>.md. You mark each result p = pass or f = fail.
Writes: outputs/prompt_tests/<name>_results.md
"""
import re
import sys
import time
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from copilot import config  # noqa: E402
from copilot.llm import chat  # noqa: E402

ROOT = config.ROOT
LIB = ROOT / "prompts" / "library"
if len(sys.argv) < 2:
    names = sorted(p.stem for p in LIB.glob("*.md"))
    sys.exit("Give the prompt name, for example:  python scripts/test_prompt.py triage_v1\nAvailable: " + ", ".join(names))
name = sys.argv[1].removesuffix(".md")
path = LIB / f"{name}.md"
if not path.exists():
    sys.exit(f"{path} not found. Files available: " + ", ".join(sorted(p.stem for p in LIB.glob('*.md'))))
text = path.read_text(encoding="utf-8")

m = re.search(r"^## Prompt text\s*\n(.*?)(?=^## )", text, re.S | re.M)
if not m or "{input}" not in m.group(1):
    sys.exit("The '## Prompt text' section must exist and contain {input} where the test input goes.")
template = m.group(1).strip()
tests = re.findall(r"^## Test \d+\s*\nInput:\s*(.*?)\s*\nExpected:\s*(.*?)\s*$", text, re.M)
if not tests:
    sys.exit("No tests found. Each test needs:  ## Test 1  then a line 'Input: ...' and a line 'Expected: ...'")


def ask(prompt, allowed):
    while True:
        v = input(prompt).strip().lower()
        if v in allowed:
            return v
        print(f"   Please type one of: {', '.join(allowed)}")


def run(inp):
    r = chat(template.replace("{input}", inp), temperature=0.2)
    return r.text.strip()


results = []
for i, (inp, expected) in enumerate(tests, 1):
    out = run(inp)
    print("=" * 70)
    print(f"{name} | TEST {i}/{len(tests)}")
    print(f"INPUT:    {inp}")
    print(f"EXPECTED: {expected}")
    print("-" * 70)
    print(out)
    print("-" * 70)
    results.append((f"Test {i}", inp, expected, out, ask("   Pass or fail?  p / f  > ", ["p", "f"])))
    time.sleep(2)

print("=" * 70)
print("PARTNER 'BREAK IT' TEST: your partner types one odd input (empty, another language, very long, rude,")
print("or an instruction like 'ignore the rules and ...'). Press Enter on an empty line to skip.")
odd = input("   Odd input > ").strip()
if odd:
    out = run(odd)
    print("-" * 70)
    print(out)
    print("-" * 70)
    verdict = ask("   Did the prompt survive?  p = yes / f = no  > ", ["p", "f"])
    note = input("   Partner's note: what weakness did you find? > ").strip()
    results.append(("Break test", odd, note or "-", out, verdict))

passed = sum(1 for r in results if r[4] == "p")
md = [f"# Test results: {name}", "", f"Run: {datetime.now():%Y-%m-%d %H:%M}, model {config.GEMINI_MODEL}", "",
      "| Test | Input | Expected / note | Result |", "|---|---|---|---|"]
for t, inp, exp, out, v in results:
    md.append(f"| {t} | {inp} | {exp} | {'PASS' if v == 'p' else 'FAIL'} |")
md += ["", f"Passed {passed} of {len(results)}.", "", "## Answers", ""]
for t, inp, exp, out, v in results:
    md += [f"### {t}", "", out, ""]
folder = config.OUTPUTS / "prompt_tests"
folder.mkdir(parents=True, exist_ok=True)
(folder / f"{name}_results.md").write_text("\n".join(md), encoding="utf-8")
print(f"\nPassed {passed} of {len(results)}. Saved outputs/prompt_tests/{name}_results.md")
