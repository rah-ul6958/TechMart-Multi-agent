import os
import uuid
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from backend.auth import require_admin
from backend.config.settings import settings
from backend.rag.ingestion import ingest_document
from backend.rag.vectorstore.chroma_store import ChromaStore

router = APIRouter()


@router.post("/upload")
async def upload_document(file: UploadFile = File(...), user: dict = Depends(require_admin)):
    upload_dir = settings.KNOWLEDGE_BASE_DIR
    os.makedirs(upload_dir, exist_ok=True)

    file_path = os.path.join(upload_dir, file.filename)
    content = await file.read()
    with open(file_path, "wb") as f:
        f.write(content)

    store = ChromaStore()
    chunks = ingest_document(file_path, store)

    return {"filename": file.filename, "chunks_ingested": chunks}


@router.get("/documents")
async def list_documents(user: dict = Depends(require_admin)):
    kb_dir = settings.KNOWLEDGE_BASE_DIR
    if not os.path.exists(kb_dir):
        return {"documents": []}
    files = [f for f in os.listdir(kb_dir) if f.endswith((".pdf", ".txt", ".md"))]
    return {"documents": files}


@router.delete("/documents/{filename}")
async def delete_document(filename: str, user: dict = Depends(require_admin)):
    file_path = os.path.join(settings.KNOWLEDGE_BASE_DIR, filename)
    if os.path.exists(file_path):
        os.remove(file_path)
    return {"detail": f"Document {filename} deleted"}
