"""Lab 5 (Day 5): search the vector database by meaning.

Run:
    python scripts/search.py "my parcel never came"                 # top 3 chunks
    python scripts/search.py "my parcel never came" --k 5           # top 5
    python scripts/search.py "coupon not working" --category billing  # only billing chunks
    python scripts/search.py                                        # ask many questions, log hits and misses

Interactive mode writes: outputs/query_log.md
"""
import argparse
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from copilot.llm import embed  # noqa: E402
from copilot.vectordb import collection  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("query", nargs="*")
ap.add_argument("--k", type=int, default=3)
ap.add_argument("--category", default=None)
args = ap.parse_args()

col = collection()
if col.count() == 0:
    sys.exit("The vector database is empty. Run first:  python scripts/build_index.py")


def search(q, k=args.k, category=args.category):
    v = embed([q], task_type="RETRIEVAL_QUERY")
    r = col.query(query_embeddings=v.tolist(), n_results=k,
                  where={"category": category} if category else None)
    return list(zip(r["documents"][0], r["metadatas"][0], r["distances"][0]))


def show(q, hits):
    print("\n" + "=" * 78 + f"\nQUERY: {q}" + (f"   (only category={args.category})" if args.category else "") + "\n" + "-" * 78)
    for rank, (doc, meta, dist) in enumerate(hits, 1):
        print(f" {rank}. similarity {1 - dist:.3f}  {meta['source']}  chunk {meta['chunk']}  [{meta['category']}]")
        print("    " + doc[:220].replace("\n", " ") + ("..." if len(doc) > 220 else ""))


if args.query:
    q = " ".join(args.query)
    show(q, search(q))
    sys.exit()

print("Type a question and press Enter. Empty line = finish.")
log = []
while True:
    q = input("\nQuestion > ").strip()
    if not q:
        break
    hits = search(q)
    show(q, hits)
    while (a := input("   Is the right answer in the top results? y / n  > ").strip().lower()) not in ("y", "n"):
        pass
    note = input("   Note (optional, e.g. which file should have come first) > ").strip()
    log.append((q, hits[0][1]["source"], a, note))

if log:
    path = ROOT / "outputs" / "query_log.md"
    path.parent.mkdir(exist_ok=True)
    new = not path.exists()
    with path.open("a", encoding="utf-8") as f:
        if new:
            f.write("# Query log\n\n| Date and time | Question | Top result | Hit? | Note |\n|---|---|---|---|---|\n")
        for q, top, a, note in log:
            f.write(f"| {datetime.now():%Y-%m-%d %H:%M} | {q} | {top} | {'hit' if a == 'y' else 'MISS'} | {note or '-'} |\n")
    hits = sum(1 for x in log if x[2] == "y")
    print(f"\n{hits} hits, {len(log) - hits} misses. Added {len(log)} lines to outputs/query_log.md")
