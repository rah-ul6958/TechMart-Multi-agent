import os
import json
import uuid
import chromadb
from typing import List, Dict, Optional
from backend.config.settings import settings
from backend.rag.embeddings import generate_embeddings, generate_query_embedding


class ChromaStore:
    def __init__(self):
        self.client = chromadb.PersistentClient(path=settings.VECTOR_STORE_PATH)
        self.collection = self.client.get_or_create_collection(
            name="knowledge_base",
            metadata={"hnsw:space": "cosine"},
        )

    def add_documents(self, documents: List[Dict]):
        texts = [doc["content"] for doc in documents]
        embeddings = generate_embeddings(texts)

        ids = [doc.get("chunk_id", str(uuid.uuid4())) for doc in documents]
        metadatas = [
            {"source": doc.get("source", "unknown"), "chunk_id": doc.get("chunk_id", ids[i])}
            for i, doc in enumerate(documents)
        ]

        self.collection.add(
            ids=ids,
            documents=texts,
            embeddings=embeddings,
            metadatas=metadatas,
        )

    def search(self, query: str, top_k: int = None) -> List[Dict]:
        k = top_k or settings.TOP_K_RESULTS
        query_embedding = generate_query_embedding(query)

        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=k,
        )

        documents = []
        if results and results["documents"]:
            for i, doc in enumerate(results["documents"][0]):
                metadata = results["metadatas"][0][i] if results["metadatas"] else {}
                distance = results["distances"][0][i] if results["distances"] else 0
                documents.append({
                    "content": doc,
                    "source": metadata.get("source", "unknown"),
                    "chunk_id": metadata.get("chunk_id", ""),
                    "score": 1 - distance,
                })

        return documents

    def get_stats(self) -> Dict:
        count = self.collection.count()
        return {
            "total_documents": count,
            "collection_name": "knowledge_base",
        }

    def delete_all(self):
        self.client.delete_collection("knowledge_base")
        self.collection = self.client.get_or_create_collection(
            name="knowledge_base",
            metadata={"hnsw:space": "cosine"},
        )
