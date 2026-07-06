from typing import List
import google.generativeai as genai
from backend.config.settings import settings

_client = None


def _get_client():
    global _client
    if _client is None:
        genai.configure(api_key=settings.GEMINI_API_KEY)
    return genai


def generate_embeddings(texts: List[str]) -> List[List[float]]:
    client = _get_client()
    result = genai.embed_content(
        model="models/text-embedding-004",
        content=texts,
        task_type="retrieval_document",
    )
    return [e for e in result["embedding"]]


def generate_query_embedding(query: str) -> List[float]:
    client = _get_client()
    result = genai.embed_content(
        model="models/text-embedding-004",
        content=query,
        task_type="retrieval_query",
    )
    return result["embedding"]
