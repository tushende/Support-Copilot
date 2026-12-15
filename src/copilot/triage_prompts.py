"""Prompts for ticket triage (Day 3 Lab 3). Extra examples live in prompts/triage_extra_examples.txt."""
from pathlib import Path

from . import config

SYSTEM = (
    "You are a support triage assistant. Classify the ticket between triple quotes. "
    'Return ONLY JSON: {"category": "billing|technical|account|shipping|other", '
    '"priority": "low|medium|high"}. High priority means money at risk, security, '
    "or production down."
)

FEW_SHOT = '''Examples:
Ticket: """I was billed for a plan I cancelled last month.""" -> {"category":"billing","priority":"medium"}
Ticket: """Production API is returning 502 for all customers.""" -> {"category":"technical","priority":"high"}
Ticket: """How do I change my display name?""" -> {"category":"account","priority":"low"}
Ticket: """My parcel shows delivered but is not here.""" -> {"category":"shipping","priority":"high"}
Ticket: """Nice product, keep it up!""" -> {"category":"other","priority":"low"}
Ticket: """I see logins from a country I have never visited.""" -> {"category":"account","priority":"high"}
'''

EXTRA_FILE = config.ROOT / "prompts" / "triage_extra_examples.txt"


def extra_examples() -> str:
    """Reads lines like:  ticket text | category | priority   (lines starting with # are ignored)."""
    if not EXTRA_FILE.exists():
        return ""
    lines = []
    for raw in EXTRA_FILE.read_text(encoding="utf-8").splitlines():
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        parts = [p.strip() for p in raw.split("|")]
        if len(parts) == 3:
            text, cat, pri = parts
            lines.append(f'Ticket: """{text}""" -> {{"category":"{cat}","priority":"{pri}"}}')
    return "\n".join(lines) + ("\n" if lines else "")


def build_prompt(ticket_text: str, mode: str = "zero") -> str:
    """mode: zero = no examples, few = 6 examples, few+ = 6 examples plus your extra ones."""
    shots = ""
    if mode in ("few", "few+"):
        shots = FEW_SHOT
    if mode == "few+":
        shots += extra_examples()
    return f'{shots}\nTicket: """{ticket_text}""" ->' if shots else f'Ticket: """{ticket_text}""" ->'
