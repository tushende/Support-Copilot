"""Day 4 practice: check every prompt in prompts/library and write an index.

Run:    python scripts/library_check.py
Checks each prompt file has: a Purpose, a Prompt text with {input}, an Output format and at least 3 tests.
Writes: prompts/library_index.md (one row per prompt, with its latest test result if you ran test_prompt.py)
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LIB = ROOT / "prompts" / "library"
RES = ROOT / "outputs" / "prompt_tests"

rows, problems = [], 0
for p in sorted(LIB.glob("*.md")):
    t = p.read_text(encoding="utf-8")
    purpose = re.search(r"^## Purpose\s*\n(.+?)(?=^## |\Z)", t, re.S | re.M)
    ptext = re.search(r"^## Prompt text\s*\n(.+?)(?=^## |\Z)", t, re.S | re.M)
    tests = re.findall(r"^## Test \d+\s*\nInput:.+?\nExpected:.+?$", t, re.M)
    issues = []
    if not purpose:
        issues.append("no ## Purpose")
    if not ptext:
        issues.append("no ## Prompt text")
    elif "{input}" not in ptext.group(1):
        issues.append("Prompt text has no {input}")
    if "## Output format" not in t:
        issues.append("no ## Output format")
    if len(tests) < 3:
        issues.append(f"only {len(tests)} tests (need 3)")
    if not re.search(r"_v\d+$", p.stem):
        issues.append("name should end with a version, like _v1")
    result = "-"
    rf = RES / f"{p.stem}_results.md"
    if rf.exists():
        m = re.search(r"Passed (\d+) of (\d+)", rf.read_text(encoding="utf-8"))
        result = f"{m.group(1)}/{m.group(2)}" if m else "?"
    status = "OK " if not issues else "FIX"
    problems += bool(issues)
    print(f"[{status}] {p.stem:22} tests={len(tests)}  last result={result}" + (f"   -> {'; '.join(issues)}" if issues else ""))
    rows.append(f"| {p.stem} | {purpose.group(1).strip().splitlines()[0] if purpose else '-'} | {len(tests)} | {result} | {'OK' if not issues else '; '.join(issues)} |")

idx = ["# Prompt library index", "", "Made by scripts/library_check.py. Last result = passed tests in outputs/prompt_tests/.", "",
       "| Prompt | Purpose | Tests | Last result | Check |", "|---|---|---|---|---|", *rows, ""]
(ROOT / "prompts" / "library_index.md").write_text("\n".join(idx), encoding="utf-8")
print(f"\n{len(rows)} prompts, {problems} need fixing. Saved prompts/library_index.md")
if len(rows) < 8:
    print(f"Prompt library v1 needs at least 8 prompts: add {8 - len(rows)} more.")
sys.exit(1 if problems else 0)
