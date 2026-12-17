"""Environment check. Run:  python scripts/check_env.py"""
import importlib
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

ok = True


def show(label, good, detail=""):
    global ok
    ok = ok and good
    print(f"[{'OK ' if good else 'FIX'}] {label} {detail}")


show("Python 3.12+", sys.version_info >= (3, 12), sys.version.split()[0])
for pkg in ("dotenv", "google.genai", "numpy", "tiktoken", "pydantic", "pytest", "chromadb"):
    try:
        importlib.import_module(pkg)
        show(f"package {pkg}", True)
    except ImportError:
        show(f"package {pkg}", False, "-> run: pip install -r requirements.txt")

for tool, args in (("git", ["--version"]), ("docker", ["--version"]), ("psql", ["--version"])):
    path = shutil.which(tool)
    if path:
        out = subprocess.run([tool, *args], capture_output=True, text=True).stdout.strip()
        show(tool, True, out)
    else:
        show(tool, tool != "psql", "-> not on PATH" + (" (OK for Day 1; needed from Day 11)" if tool == "psql" else ""))

from copilot import config  # noqa: E402

has_key = bool(config.GEMINI_API_KEY) and not config.GEMINI_API_KEY.startswith("paste-")
show(".env has GEMINI_API_KEY", has_key)

if has_key:
    from copilot.llm import client
    try:
        names = [m.name.replace("models/", "") for m in client().models.list()]
        gen = [n for n in names if n.startswith("gemini") and "embedding" not in n]
        show("API key works", True, f"({len(names)} models visible)")
        for m in (config.GEMINI_MODEL, config.GEMINI_MODEL_2, config.GEMINI_MODEL_3):
            show(f"model {m} available", m in names,
                 "" if m in names else "-> pick another ID from the list below and put it in .env")
        try:
            from copilot.llm import embed
            v = embed(["hello world"])
            show(f"embedding model {config.GEMINI_EMBED}", v.shape == (1, config.EMBED_DIM), f"(vector of {v.shape[1]} numbers)")
        except Exception as e:  # noqa: BLE001
            show(f"embedding model {config.GEMINI_EMBED}", False, f"-> {e}")
        print("\nGemini text models your key can use:")
        for n in sorted(gen):
            print("   ", n)
    except Exception as e:  # noqa: BLE001
        show("API key works", False, f"-> {e}")

print("\nALL GOOD - you are ready for the labs" if ok else "\nFix the [FIX] lines, then run this again.")
