"""Lab 5 (Day 5): load documents into the Chroma vector database, with metadata.

Run:    python scripts/build_index.py
Reads:  every .md and .txt file in data/kb/ and data/project_docs/
Does:   splits each file into chunks -> turns each chunk into a vector with Gemini ->
        stores text + vector + metadata (source file, category, chunk number) in vectordb/
Safe to run again: it rebuilds the index from scratch each time.
"""
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from copilot.chunking import chunk_text  # noqa: E402
from copilot.llm import embed  # noqa: E402
from copilot.vectordb import collection  # noqa: E402

FOLDERS = [ROOT / "data" / "kb", ROOT / "data" / "project_docs"]
# Categories for the Day 1 sample files, which have no "Category:" line
KNOWN = {"refund_policy": "billing", "shipping": "shipping", "password_reset": "account",
         "data_privacy": "account", "sla": "support", "escalation": "support"}

ids, docs, metas = [], [], []
for folder in FOLDERS:
    for p in sorted(folder.glob("*")):
        if p.suffix not in (".md", ".txt") or p.name == "README.txt":
            continue
        text = p.read_text(encoding="utf-8").strip()
        if not text:
            continue
        m = re.search(r"^Category:\s*(\S+)", text, re.M | re.I)
        category = m.group(1).lower() if m else KNOWN.get(p.stem, "general")
        title = text.splitlines()[0].lstrip("# ").strip()
        for n, chunk in enumerate(chunk_text(text)):
            ids.append(f"{p.stem}-{n}")
            docs.append(chunk)
            metas.append({"source": p.name, "category": category, "chunk": n, "title": title,
                          "folder": folder.name})

if not docs:
    sys.exit("No documents found in data/kb or data/project_docs. Run: python scripts/make_sample_data.py")

print(f"{len({m['source'] for m in metas})} files -> {len(docs)} chunks. Embedding with Gemini...")
vectors = embed(docs, task_type="RETRIEVAL_DOCUMENT")
col = collection(reset=True)
col.add(ids=ids, documents=docs, embeddings=vectors.tolist(), metadatas=metas)

print(f"Stored {col.count()} chunks in vectordb/ (collection '{col.name}', {vectors.shape[1]} dimensions).\n")
print("Chunks per category:")
for cat, n in sorted(Counter(m["category"] for m in metas).items()):
    print(f"  {cat:10} {n}")
print("\nExample chunk:", ids[0], metas[0])
print("  " + docs[0][:160].replace("\n", " ") + " ...")
print("\nNext: python scripts/search.py \"my parcel never came\"")
