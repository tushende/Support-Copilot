# Vector store comparison (Day 5)

| | Chroma | pgvector | FAISS |
|---|---|---|---|
| What it is | A small vector database you run inside Python | An extension that adds vectors to PostgreSQL | A library of fast search algorithms from Meta |
| Set-up | pip install chromadb, a local folder | PostgreSQL + the vector extension (Docker) | pip install faiss-cpu |
| Metadata filters | Yes (where={...}) | Yes, full SQL | No, you store metadata yourself |
| Best for | Learning, prototypes, small apps | Apps that already use PostgreSQL; production with SQL | Very large in-memory search, research |
| Cost | Free, open source | Free, open source | Free, open source |
| In this course | Day 5 (today) | Day 11 onwards | Mentioned only |

## Approximate nearest neighbour (ANN)
Comparing a question with every stored vector is exact but slow for millions of chunks.
ANN indexes such as HNSW (used by Chroma and pgvector) build a graph of near neighbours and
search only part of it: much faster, and almost always the same top results.

## My choice for my project (write 2 lines)
- 
