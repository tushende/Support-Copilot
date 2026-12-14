"""Day 2 Lab 5: score 3 use cases and record the chosen project.
Run:  python scripts/choose_project.py
Writes: project_choice.md
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from copilot import config  # noqa: E402

CRITERIA = [
    ("value", "Business value: how much would it help? (1 = little, 5 = a lot)"),
    ("data", "Data availability: do we have the documents and records? (1 = none, 5 = all)"),
    ("feasibility", "Feasibility in 36 days (1 = very hard, 5 = easy)"),
    ("risk", "Risk if it goes wrong (1 = low risk, 5 = high risk)"),
]
SUGGESTED = ["Support Copilot", "HR Policy Agent", "Loan/KYC Assistant"]


def ask_score(text):
    while True:
        v = input(f"   {text}: ").strip()
        if v in ("1", "2", "3", "4", "5"):
            return int(v)
        print("   Please type a number from 1 to 5.")


def ask_text(text, default=""):
    v = input(f"{text}{f' [{default}]' if default else ''}: ").strip()
    return v or default


print("Score 3 use cases. Press Enter/Return to accept a suggested name.\n")
cases = []
for i in range(3):
    name = ask_text(f"Use case {i + 1} name", SUGGESTED[i])
    s = {k: ask_score(q) for k, q in CRITERIA}
    s["total"] = s["value"] + s["data"] + s["feasibility"] + (6 - s["risk"])  # low risk scores high
    cases.append((name, s))
    print(f"   -> total {s['total']} / 20\n")

cases.sort(key=lambda c: -c[1]["total"])
print("Ranking:")
for name, s in cases:
    print(f"  {s['total']:>2}/20  {name}")

chosen = ask_text("\nChosen use case (after your pitch and trainer sign-off)", cases[0][0])
problem = ask_text("One-paragraph problem statement")
measures = [ask_text(f"Success measure {i + 1} (something you can count)",
                     ["Answers correct on 80% of the golden set",
                      "Ticket category correct on 90% of the labelled tickets",
                      "Every data change needs human approval"][i]) for i in range(3)]

md = ["# Project choice", "", "| Use case | Value | Data | Feasibility | Risk | Total (/20) |",
      "|---|---|---|---|---|---|"]
for name, s in cases:
    md.append(f"| {name} | {s['value']} | {s['data']} | {s['feasibility']} | {s['risk']} | {s['total']} |")
md += ["", "Total = value + data + feasibility + (6 - risk), so lower risk scores higher.", "",
       f"## Chosen use case: {chosen}", "", "## Problem statement", "", problem, "", "## Success measures", ""]
md += [f"{i}. {m}" for i, m in enumerate(measures, 1)]
md += ["", "Trainer sign-off: ____________________   Date: ____________", ""]
(config.ROOT / "project_choice.md").write_text("\n".join(md), encoding="utf-8")
print("\nSaved project_choice.md")
