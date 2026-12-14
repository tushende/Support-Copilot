"""Lab 1: first LLM call.  Run:  python hello_llm.py"""
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

from copilot import config  # noqa: E402
from copilot.llm import chat  # noqa: E402

PROMPT = "In two sentences, explain what a token is to a new developer."
TEMPERATURES = (0.0, 1.5)
MODELS = (config.GEMINI_MODEL, config.GEMINI_MODEL_2)

config.OUTPUTS.mkdir(exist_ok=True)
log = config.OUTPUTS / "hello_log.md"
lines = [f"\n## Run at {datetime.now():%Y-%m-%d %H:%M:%S}\n", f"Prompt: {PROMPT}\n"]

for model in MODELS:
    for temp in TEMPERATURES:
        r = chat(PROMPT, model=model, temperature=temp)
        head = (f"[{model} | temperature={temp}] input={r.input_tokens} output={r.output_tokens} "
                f"thinking={r.thinking_tokens} time={r.latency_s:.2f}s")
        print(head)
        print(r.text.strip(), "\n")
        lines += [f"\n**{head}**\n\n", r.text.strip() + "\n"]

with log.open("a", encoding="utf-8") as f:
    f.writelines(lines)
print(f"Saved this run to {log.relative_to(config.ROOT)}")
