"""Lab 4 (Day 5): turn 30 sentences into vectors, measure cosine similarity with NumPy,
and compare search by MEANING (embeddings) with search by WORDS (keywords).

Run:
    python scripts/similarity.py                    # uses data/similarity_queries.txt
    python scripts/similarity.py "your own question"

Writes: outputs/similarity_report.md
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import numpy as np  # noqa: E402

from copilot import config  # noqa: E402
from copilot.llm import embed  # noqa: E402


def lines(path):
    return [x.strip() for x in path.read_text(encoding="utf-8").splitlines() if x.strip() and not x.startswith("#")]


def cosine(a, b):
    """Cosine similarity, written out: dot product divided by the two lengths.
    1.0 = same direction (same meaning), 0 = unrelated."""
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))


STOP = {"i", "my", "the", "a", "an", "to", "for", "of", "is", "it", "in", "on", "and", "but", "me", "can", "do", "how",
        "when", "was", "has", "get", "not", "yet", "you", "your", "with", "one", "same", "after", "by"}


def words(s):
    return {w for w in re.findall(r"[a-z']+", s.lower()) if w not in STOP}


def keyword_score(q, s):
    """Old-style search: share of words in common (Jaccard). No understanding of meaning."""
    a, b = words(q), words(s)
    return len(a & b) / len(a | b) if a | b else 0.0


sentences = lines(ROOT / "data" / "sentences.txt")
queries = [" ".join(sys.argv[1:])] if len(sys.argv) > 1 else lines(ROOT / "data" / "similarity_queries.txt")

print(f"Embedding {len(sentences)} sentences with {config.GEMINI_EMBED} ...")
S = embed(sentences, task_type="SEMANTIC_SIMILARITY")
print(f"Each sentence is now a vector of {S.shape[1]} numbers. First 5 numbers of sentence 1: {np.round(S[0][:5], 3)}")

a, b = 0, 1
print(f"\nCosine check, written by hand:\n  '{sentences[a]}'\n  '{sentences[b]}'\n  cosine = {cosine(S[a], S[b]):.3f}")
far = int(np.argmin(S @ S[a]))
print(f"  vs '{sentences[far]}' -> {cosine(S[a], S[far]):.3f}  (least similar to sentence 1)")

M = S @ S.T   # all 900 cosine scores at once (vectors are already length 1)
np.fill_diagonal(M, -1)
i, j = np.unravel_index(np.argmax(M), M.shape)
print(f"\nMost similar pair of all: {M[i, j]:.3f}\n  '{sentences[i]}'\n  '{sentences[j]}'")

Q = embed(queries, task_type="SEMANTIC_SIMILARITY")
md = ["# Similarity report", "", f"Model: {config.GEMINI_EMBED}, {S.shape[1]} dimensions, {len(sentences)} sentences.", "",
      "| Question | Best by meaning (cosine) | Best by keywords (overlap) | Same? |", "|---|---|---|---|"]
for qi, q in enumerate(queries):
    sem = S @ Q[qi]
    kw = np.array([keyword_score(q, s) for s in sentences])
    top_sem = np.argsort(-sem)[:3]
    top_kw = np.argsort(-kw)[:3]
    print("\n" + "=" * 78 + f"\nQUESTION: {q}\n" + "-" * 78)
    print("  By meaning (embeddings):")
    for k in top_sem:
        print(f"    {sem[k]:.3f}  {sentences[k]}")
    print("  By keywords (shared words):")
    for k in top_kw:
        print(f"    {kw[k]:.3f}  {sentences[k] if kw[k] > 0 else '(no shared words)'}")
    best_kw = sentences[top_kw[0]] if kw[top_kw[0]] > 0 else "(no shared words)"
    md.append(f"| {q} | {sentences[top_sem[0]]} ({sem[top_sem[0]]:.2f}) | {best_kw} ({kw[top_kw[0]]:.2f}) | "
              f"{'yes' if top_sem[0] == top_kw[0] and kw[top_kw[0]] > 0 else 'no'} |")

md += ["", "## What I noticed (write 2 sentences)", "", "- ", ""]
out = ROOT / "outputs" / "similarity_report.md"
out.parent.mkdir(exist_ok=True)
out.write_text("\n".join(md), encoding="utf-8")
print("\nSaved outputs/similarity_report.md - open it and write what you noticed.")
