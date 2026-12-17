"""One small wrapper around the Gemini API. Every lab in the course calls chat()."""
from __future__ import annotations

import time
from dataclasses import dataclass

from . import config

_client = None


@dataclass
class LLMResult:
    text: str
    input_tokens: int
    output_tokens: int
    thinking_tokens: int
    model: str
    latency_s: float


def client():
    global _client
    if _client is None:
        if not config.GEMINI_API_KEY or config.GEMINI_API_KEY.startswith("paste-"):
            raise SystemExit("GEMINI_API_KEY is missing. Put your key in the .env file.")
        from google import genai
        _client = genai.Client(api_key=config.GEMINI_API_KEY)
    return _client


def _config(system, temperature, json_mode, thinking, max_tokens, schema=None):
    from google.genai import types
    kw = {}
    if system:
        kw["system_instruction"] = system
    if temperature is not None:
        kw["temperature"] = temperature
    if json_mode or schema is not None:
        kw["response_mime_type"] = "application/json"
    if schema is not None:
        kw["response_schema"] = schema  # a Pydantic model (Day 4): Gemini must follow it
    if thinking:
        kw["thinking_config"] = types.ThinkingConfig(thinking_level=thinking)
    if max_tokens:
        kw["max_output_tokens"] = max_tokens
    return types.GenerateContentConfig(**kw)


def chat(prompt: str, system: str | None = None, temperature: float | None = None,
         model: str | None = None, json_mode: bool = False,
         thinking: str | None = "default", max_tokens: int | None = None,
         retries: int = 3, schema=None) -> LLMResult:
    model = model or config.GEMINI_MODEL
    if thinking == "default":
        thinking = config.THINKING_LEVEL
    for attempt in range(retries + 1):
        t0 = time.perf_counter()
        try:
            r = client().models.generate_content(
                model=model, contents=prompt,
                config=_config(system, temperature, json_mode, thinking, max_tokens, schema))
            break
        except Exception as e:  # noqa: BLE001 - keep the lab simple
            msg = str(e)
            if thinking and "thinking" in msg.lower():
                print(f"  ({model} does not accept thinking_level={thinking}; retrying without it)")
                thinking = None
                continue
            if ("429" in msg or "RESOURCE_EXHAUSTED" in msg) and attempt < retries:
                print("  rate limit hit - waiting 60 seconds, then retrying...")
                time.sleep(60)
                continue
            raise
    u = r.usage_metadata
    return LLMResult(
        text=r.text or "",
        input_tokens=(u.prompt_token_count or 0) if u else 0,
        output_tokens=(u.candidates_token_count or 0) if u else 0,
        thinking_tokens=(u.thoughts_token_count or 0) if u else 0,
        model=model,
        latency_s=time.perf_counter() - t0,
    )


def ask(prompt: str, **kw) -> str:
    return chat(prompt, **kw).text


def count_tokens(text: str, model: str | None = None) -> int:
    """Ask Gemini how many tokens this text is (free call, no generation)."""
    r = client().models.count_tokens(model=model or config.GEMINI_MODEL, contents=text)
    return r.total_tokens or 0


def embed(texts: list[str], task_type: str | None = None, batch: int = 64, retries: int = 3):
    """Used from Day 5. Turns texts into L2-normalised vectors (a NumPy array, one row per text).

    task_type helps Gemini make better vectors:
      RETRIEVAL_DOCUMENT for texts you store, RETRIEVAL_QUERY for search questions,
      SEMANTIC_SIMILARITY for comparing sentences with each other.
    """
    import numpy as np
    from google.genai import types
    cfg = {"output_dimensionality": config.EMBED_DIM}
    if task_type:
        cfg["task_type"] = task_type
    out: list[list[float]] = []
    for i in range(0, len(texts), batch):
        for attempt in range(retries + 1):
            try:
                r = client().models.embed_content(
                    model=config.GEMINI_EMBED, contents=texts[i:i + batch],
                    config=types.EmbedContentConfig(**cfg))
                break
            except Exception as e:  # noqa: BLE001
                if ("429" in str(e) or "RESOURCE_EXHAUSTED" in str(e)) and attempt < retries:
                    print("  rate limit hit - waiting 60 seconds, then retrying...")
                    time.sleep(60)
                    continue
                raise
        out += [e.values for e in r.embeddings]
    v = np.array(out, dtype=np.float32)
    return v / np.linalg.norm(v, axis=1, keepdims=True)
