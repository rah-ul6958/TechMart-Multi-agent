from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from backend.auth import require_admin
from backend.database.repositories import UserRepository, AnalyticsRepository, TicketRepository
from backend.rag.ingestion import ingest_knowledge_base
from backend.config.settings import settings

router = APIRouter()


@router.get("/dashboard")
async def admin_dashboard(user: dict = Depends(require_admin)):
    stats = await AnalyticsRepository.get_dashboard_stats()
    users = await UserRepository.get_all(limit=50)
    tickets = await TicketRepository.get_all(limit=50)
    return {
        "stats": stats,
        "users": [{"user_id": u["user_id"], "username": u["username"], "email": u["email"]} for u in users],
        "tickets": tickets,
    }


@router.get("/users")
async def list_users(user: dict = Depends(require_admin)):
    users = await UserRepository.get_all()
    return {"users": [{"user_id": u["user_id"], "username": u["username"], "email": u["email"], "role": u.get("role")} for u in users]}


@router.get("/tickets")
async def list_tickets(user: dict = Depends(require_admin)):
    tickets = await TicketRepository.get_all()
    return {"tickets": tickets}


@router.post("/tickets/{ticket_id}/resolve")
async def resolve_ticket(ticket_id: str, user: dict = Depends(require_admin)):
    await TicketRepository.update_status(ticket_id, "resolved")
    return {"detail": "Ticket resolved"}


@router.post("/reindex")
async def reindex_knowledge_base(user: dict = Depends(require_admin)):
    total = ingest_knowledge_base(kb_dir=settings.KNOWLEDGE_BASE_DIR)
    return {"detail": f"Re-indexed {total} chunks"}
