import uuid
import time
from fastapi import APIRouter, Depends
from backend.database.models.schemas import ChatRequest, ChatResponse
from backend.database.repositories import SessionRepository, MessageRepository, AnalyticsRepository
from backend.auth import get_current_user
from backend.agents.router.agent_router import AgentRouter
from backend.rag.retriever import RAGRetriever

router = APIRouter()
agent_router = AgentRouter()
rag_retriever = RAGRetriever()


@router.post("/", response_model=ChatResponse)
async def chat(request: ChatRequest, user: dict = Depends(get_current_user)):
    session_id = request.session_id or str(uuid.uuid4())
    user_id = user.get("user_id") if user else None

    session = await SessionRepository.find_by_id(session_id)
    if not session:
        await SessionRepository.create(session_id, user_id)

    await MessageRepository.create(session_id, {
        "role": "user",
        "content": request.message,
    })

    history = await MessageRepository.get_recent_history(session_id, limit=20)

    start_time = time.time()
    retrieved_context = rag_retriever.retrieve(request.message)

    response_text, agent_name, intent, sentiment = agent_router.route(
        query=request.message,
        context=retrieved_context,
        history=[{"role": m["role"], "content": m["content"]} for m in history],
    )
    response_time = time.time() - start_time

    await MessageRepository.create(session_id, {
        "role": "assistant",
        "content": response_text,
        "agent": agent_name,
        "intent": intent,
        "sentiment": sentiment,
        "sources": [c.get("source", "") for c in retrieved_context] if retrieved_context else [],
    })

    await AnalyticsRepository.record_conversation(
        session_id=session_id,
        agent=agent_name,
        intent=intent,
        response_time=response_time,
        sentiment=sentiment or "neutral",
    )

    return ChatResponse(
        response=response_text,
        session_id=session_id,
        agent=agent_name,
        intent=intent,
        sentiment=sentiment,
        sources=[c.get("source", "") for c in retrieved_context] if retrieved_context else [],
    )


@router.get("/sessions")
async def get_sessions(user: dict = Depends(get_current_user)):
    user_id = user.get("user_id") if user else None
    sessions = await SessionRepository.get_user_sessions(user_id) if user_id else []
    return {"sessions": sessions}


@router.get("/history/{session_id}")
async def chat_history(session_id: str):
    messages = await MessageRepository.get_session_messages(session_id)
    return {"session_id": session_id, "messages": messages}


@router.delete("/sessions/{session_id}")
async def delete_session(session_id: str):
    await SessionRepository.delete(session_id)
    return {"detail": "Session deleted"}


@router.post("/sessions/{session_id}/pin")
async def pin_session(session_id: str):
    await SessionRepository.toggle_pin(session_id)
    return {"detail": "Session pin toggled"}
