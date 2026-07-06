from fastapi import APIRouter, Depends, HTTPException
from backend.database.models.schemas import TicketCreate
from backend.database.repositories import TicketRepository
from backend.auth import get_current_user

router = APIRouter()


@router.post("/", response_model=dict)
async def create_ticket(ticket: TicketCreate, user: dict = Depends(get_current_user)):
    session_id = None
    db_ticket = await TicketRepository.create(ticket, session_id)
    return db_ticket


@router.get("/")
async def list_tickets(user: dict = Depends(get_current_user)):
    tickets = await TicketRepository.get_all()
    return {"tickets": tickets}


@router.get("/{ticket_id}")
async def get_ticket(ticket_id: str):
    ticket = await TicketRepository.find_by_id(ticket_id)
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")
    return ticket
