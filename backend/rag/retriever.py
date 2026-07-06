from typing import List, Dict
from backend.rag.vectorstore.chroma_store import ChromaStore
from backend.config.settings import settings


class RAGRetriever:
    def __init__(self):
        self.store = ChromaStore()

    def retrieve(self, query: str, top_k: int = None) -> List[Dict]:
        return self.store.search(query, top_k)

    def get_stats(self) -> Dict:
        return self.store.get_stats()
