import os
import uuid
from typing import List, Dict
from PyPDF2 import PdfReader
from backend.config.settings import settings
from backend.rag.vectorstore.chroma_store import ChromaStore


def load_pdf(file_path: str) -> str:
    reader = PdfReader(file_path)
    text = ""
    for page in reader.pages:
        extracted = page.extract_text()
        if extracted:
            text += extracted + "\n"
    return text


def chunk_text(text: str, chunk_size: int = None, overlap: int = None) -> List[str]:
    size = chunk_size or settings.CHUNK_SIZE
    ov = overlap or settings.CHUNK_OVERLAP
    chunks = []
    start = 0
    while start < len(text):
        end = start + size
        chunk = text[start:end]
        if chunk.strip():
            chunks.append(chunk.strip())
        start = end - ov
    return chunks


def ingest_document(file_path: str, store: ChromaStore) -> int:
    filename = os.path.basename(file_path)

    if file_path.lower().endswith(".pdf"):
        text = load_pdf(file_path)
    else:
        with open(file_path, "r", encoding="utf-8") as f:
            text = f.read()

    chunks = chunk_text(text)

    documents = []
    for i, chunk in enumerate(chunks):
        documents.append({
            "content": chunk,
            "source": filename,
            "chunk_id": str(uuid.uuid4()),
        })

    if documents:
        store.add_documents(documents)

    return len(documents)


def ingest_knowledge_base(kb_dir: str = None) -> int:
    kb = kb_dir or settings.KNOWLEDGE_BASE_DIR
    store = ChromaStore()

    total_chunks = 0
    if not os.path.exists(kb):
        print(f"Knowledge base directory not found: {kb}")
        return total_chunks

    for filename in os.listdir(kb):
        file_path = os.path.join(kb, filename)
        if filename.lower().endswith((".pdf", ".txt", ".md")):
            print(f"Ingesting: {filename}")
            count = ingest_document(file_path, store)
            total_chunks += count
            print(f"  -> {count} chunks added")

    print(f"\nIngestion complete. Total chunks: {total_chunks}")
    stats = store.get_stats()
    print(f"Vector store stats: {stats}")
    return total_chunks
