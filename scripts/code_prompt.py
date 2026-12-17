"""Lab 2 (Day 4): prompting for code and tests - generate, refactor, explain - and VERIFY by running.

Run one of:
    python scripts/code_prompt.py pincode     # generate new code + tests
    python scripts/code_prompt.py refactor    # refactor prompts/code/messy_discount.py + tests
    python scripts/code_prompt.py explain     # explain the messy code line by line

For pincode and refactor, Gemini returns code and tests as JSON (the CodeAnswer schema).
You read the code first, then the script saves it to generated/ and runs pytest.
If tests fail, it can send the failure back to Gemini once for a fix.

Writes: generated/<module>.py, generated/test_<module>.py, outputs/code_results.md,
        outputs/explain_messy_discount.md (explain mode)
"""
import json
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from copilot.llm import chat  # noqa: E402
from copilot.schemas import CodeAnswer  # noqa: E402

task = sys.argv[1] if len(sys.argv) > 1 else ""
if task not in ("pincode", "refactor", "explain"):
    sys.exit("Use: python scripts/code_prompt.py pincode | refactor | explain")

CODE_DIR = ROOT / "prompts" / "code"
GEN = ROOT / "generated"
OUT = ROOT / "outputs"
GEN.mkdir(exist_ok=True)
OUT.mkdir(exist_ok=True)
messy = (CODE_DIR / "messy_discount.py").read_text(encoding="utf-8")


def yes(question):
    while True:
        a = input(question).strip().lower()
        if a in ("y", "n"):
            return a == "y"
        print("   please type y or n")


if task == "explain":
    prompt = ("You are a patient senior developer teaching a new graduate.\n"
              "Explain the Python code between the <code> tags line by line in plain English.\n"
              "Then list 3 problems with how it is written (not what it does), and say what each variable means.\n"
              f"<code>\n{messy}\n</code>\n"
              "Format: a numbered list for the lines, then a heading 'Problems' with 3 bullets.")
    text = chat(prompt, temperature=0.2).text
    print(text)
    (OUT / "explain_messy_discount.md").write_text(f"# Explanation of messy_discount.py\n\n{text}\n", encoding="utf-8")
    print("\nSaved outputs/explain_messy_discount.md")
    sys.exit()

prompt = (CODE_DIR / f"task_{task}.md").read_text(encoding="utf-8").replace("{messy_code}", messy)


def generate(extra=""):
    r = chat(prompt + extra, temperature=0.2, schema=CodeAnswer)
    ans = CodeAnswer.model_validate(json.loads(r.text))
    ans.module_name = re.sub(r"[^a-z0-9_]", "", ans.module_name.lower()) or task
    return ans, r


def show_and_save(ans):
    print("=" * 70)
    print(f"generated/{ans.module_name}.py")
    print("-" * 70)
    print(ans.code)
    print("=" * 70)
    print(f"generated/test_{ans.module_name}.py  ({ans.tests.count('def test')} tests)")
    print("-" * 70)
    print(ans.tests)
    print("=" * 70)
    print("How it works:\n" + ans.explanation)
    (GEN / f"{ans.module_name}.py").write_text(ans.code + "\n", encoding="utf-8")
    (GEN / f"test_{ans.module_name}.py").write_text(ans.tests + "\n", encoding="utf-8")


def run_tests(ans):
    r = subprocess.run([sys.executable, "-m", "pytest", str(GEN / f"test_{ans.module_name}.py"), "-q", "--no-header"],
                       capture_output=True, text=True, cwd=GEN)
    out = (r.stdout + r.stderr).strip()
    print(out[-2500:])
    m = re.search(r"(\d+) passed", out)
    f = re.search(r"(\d+) failed", out)
    return r.returncode == 0, int(m.group(1)) if m else 0, int(f.group(1)) if f else 0, out


print(f"Asking Gemini for: {task} ...\n")
ans, r = generate()
show_and_save(ans)
print("\nAlways READ generated code before you run it.")
if not yes("Have you read it? Run the tests now? (y/n) > "):
    sys.exit("Stopped. The files are in generated/. Run them later with:  python -m pytest generated")

ok, passed, failed, out = run_tests(ans)
attempts = 1
if not ok and yes("\nSome tests failed. Send the failure to Gemini and ask for a fix? (y/n) > "):
    extra = (f"\n\nYour previous code:\n<code>\n{ans.code}\n</code>\nYour tests:\n<tests>\n{ans.tests}\n</tests>\n"
             f"Running pytest gave:\n<output>\n{out[-2000:]}\n</output>\n"
             "Find the cause. If a test expects the wrong value, fix the test; if the code is wrong, fix the code. "
             "Return the full corrected code and tests.")
    ans, r = generate(extra)
    show_and_save(ans)
    ok, passed, failed, out = run_tests(ans)
    attempts = 2

res = OUT / "code_results.md"
if not res.exists():
    res.write_text("# Code generation results\n\n| Date and time | Task | Module | Tests passed | Tests failed | Attempts |\n|---|---|---|---|---|---|\n",
                   encoding="utf-8")
with res.open("a", encoding="utf-8") as f:
    f.write(f"| {datetime.now():%Y-%m-%d %H:%M} | {task} | {ans.module_name} | {passed} | {failed} | {attempts} |\n")
print(f"\n{'ALL TESTS PASSED' if ok else 'Some tests still fail - read the output above'}: "
      f"{passed} passed, {failed} failed. Saved a line in outputs/code_results.md")
