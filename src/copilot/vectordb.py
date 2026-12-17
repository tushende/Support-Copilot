"""Day 5: one place that opens our local Chroma vector database (folder vectordb/ in the project)."""
from . import config

COLLECTION = "support_kb"


def collection(reset: bool = False):
    import chromadb
    from chromadb.config import Settings
    client = chromadb.PersistentClient(path=str(config.ROOT / "vectordb"),
                                       settings=Settings(anonymized_telemetry=False))
    if reset:
        try:
            client.delete_collection(COLLECTION)
        except Exception:  # noqa: BLE001 - it did not exist yet
            pass
    # embedding_function=None: WE make the vectors with Gemini and hand them to Chroma.
    # cosine: compare vectors by angle, the same measure as Lab 4.
    return client.get_or_create_collection(COLLECTION, embedding_function=None,
                                           configuration={"hnsw": {"space": "cosine"}})
