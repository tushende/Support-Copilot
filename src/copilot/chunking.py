"""Day 5: split documents into chunks small enough to embed and to search well."""
import re


def chunk_text(text: str, max_chars: int = 600, overlap: int = 100) -> list[str]:
    """Split by paragraphs and headings; join small ones; split big ones with a little overlap.

    Why chunks? A vector for a whole long document is a blurry average of everything in it.
    A vector for one paragraph is sharp, so the right paragraph is found.
    Why overlap? So a sentence cut at a chunk edge still appears whole in one chunk.
    """
    parts = [p.strip() for p in re.split(r"\n\s*\n|\n(?=#)", text) if p.strip()]
    chunks, cur = [], ""
    for p in parts:
        if len(p) > max_chars:  # one huge paragraph: cut it into overlapping windows
            if cur:
                chunks.append(cur)
                cur = ""
            step = max_chars - overlap
            chunks += [p[i:i + max_chars] for i in range(0, len(p), step)]
        elif len(cur) + len(p) + 2 <= max_chars:
            cur = f"{cur}\n\n{p}" if cur else p
        else:
            chunks.append(cur)
            cur = p
    if cur:
        chunks.append(cur)
    return chunks
