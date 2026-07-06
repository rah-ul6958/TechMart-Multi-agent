#!/usr/bin/env python3
"""Ingestion script to process knowledge base documents into ChromaDB."""
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.rag.ingestion import ingest_knowledge_base
from backend.config.settings import settings


def main():
    kb_dir = sys.argv[1] if len(sys.argv) > 1 else settings.KNOWLEDGE_BASE_DIR
    print(f"Knowledge base directory: {kb_dir}")
    print(f"Vector store path: {settings.VECTOR_STORE_PATH}")
    print("-" * 50)

    total = ingest_knowledge_base(kb_dir=kb_dir)
    print(f"\nDone! Ingested {total} chunks total.")


if __name__ == "__main__":
    main()
