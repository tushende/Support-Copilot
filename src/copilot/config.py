import os
from pathlib import Path

from dotenv import load_dotenv

# Always load the .env that sits in the project root, wherever you run from
ROOT = Path(__file__).resolve().parents[2]
load_dotenv(ROOT / ".env")

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")
GEMINI_MODEL_2 = os.getenv("GEMINI_MODEL_2", "gemini-3.5-flash-lite")
GEMINI_MODEL_3 = os.getenv("GEMINI_MODEL_3", "gemini-3.1-flash-lite")
THINKING_LEVEL = os.getenv("THINKING_LEVEL", "low").strip() or None
GEMINI_EMBED = os.getenv("GEMINI_EMBED_MODEL", "gemini-embedding-001")
EMBED_DIM = int(os.getenv("EMBED_DIM", "768"))
OUTPUTS = ROOT / "outputs"
