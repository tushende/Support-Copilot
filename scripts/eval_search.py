"""Lab 6 (Day 5): measure search quality on questions with known answers.

Run:    python scripts/eval_search.py
Reads:  data/search_queries.json (12 questions) + your own lines in data/my_queries.txt
Shows:  hit@1 (right file ranked first) and hit@3 (right file in the top 3),
        for vector search AND for simple keyword search, so you can compare.
Writes: outputs/search_eval.md
"""
import json
import re
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from copilot.llm import embed  # noqa: E402
from copilot.vectordb import collection  # noqa: E402

tests = json.loads((ROOT / "data" / "search_queries.json").read_text(encoding="utf-8"))
mine = ROOT / "data" / "my_queries.txt"
if mine.exists():
    for line in mine.read_text(encoding="utf-8").splitlines():
        if line.strip() and not line.startswith("#") and line.count("|") == 1:
            q, exp = (x.strip() for x in line.split("|"))
            tests.append({"q": q, "expected": exp, "mine": True})

col = collection()
if col.count() == 0:
    sys.exit("The vector database is empty. Run first:  python scripts/build_index.py")
store = col.get(include=["documents", "metadatas"])


def words(s):
    return set(re.findall(r"[a-z0-9]+", s.lower())) - {"the", "a", "i", "my", "to", "for", "do", "how", "is", "it", "of", "you", "can", "when", "but", "on", "in", "and"}


def keyword_top(q, k=3):
    scores = {}
    for doc, meta in zip(store["documents"], store["metadatas"]):
        s = len(words(q) & words(doc))
        scores[meta["source"]] = max(scores.get(meta["source"], 0), s)
    return [src for src, s in sorted(scores.items(), key=lambda x: -x[1])[:k] if s > 0]


def vector_top(vec, k=3):
    r = col.query(query_embeddings=[vec], n_results=k * 3)
    seen = []
    for meta in r["metadatas"][0]:
        if meta["source"] not in seen:
            seen.append(meta["source"])
    return seen[:k]


print(f"Testing {len(tests)} questions ({sum(1 for t in tests if t.get('mine'))} of them yours)...\n")
V = embed([t["q"] for t in tests], task_type="RETRIEVAL_QUERY")
rows, score = [], {"v1": 0, "v3": 0, "k1": 0, "k3": 0}
for t, vec in zip(tests, V):
    vt, kt = vector_top(vec.tolist()), keyword_top(t["q"])
    v1, v3 = vt[:1] == [t["expected"]], t["expected"] in vt
    k1, k3 = kt[:1] == [t["expected"]], t["expected"] in kt
    for key, val in (("v1", v1), ("v3", v3), ("k1", k1), ("k3", k3)):
        score[key] += val
    mark = "hit " if v1 else ("top3" if v3 else "MISS")
    print(f"  {mark}  {t['q'][:52]:52}  expected {t['expected']:22} got {vt[0] if vt else '-'}")
    rows.append(f"| {t['q']} | {t['expected']} | {', '.join(vt)} | {mark.strip()} | {', '.join(kt) or '-'} |")

n = len(tests)
summary = (f"Vector search: hit@1 {score['v1']}/{n}, hit@3 {score['v3']}/{n}.  "
           f"Keyword search: hit@1 {score['k1']}/{n}, hit@3 {score['k3']}/{n}.")
md = [f"# Search evaluation ({datetime.now():%Y-%m-%d %H:%M})", "", summary, "",
      "| Question | Expected | Vector top 3 | Result | Keyword top 3 |", "|---|---|---|---|---|", *rows,
      "", "## Why did the misses fail? (write one line each)", "", "- ", ""]
(ROOT / "outputs").mkdir(exist_ok=True)
(ROOT / "outputs" / "search_eval.md").write_text("\n".join(md), encoding="utf-8")
print("\n" + summary + "\nSaved outputs/search_eval.md")
