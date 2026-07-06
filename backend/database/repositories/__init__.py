from datetime import datetime, timezone
from typing import Optional, List, Dict
import uuid
from backend.database.connection import get_database
from backend.database.models.schemas import (
    UserCreate, UserRole, ChatMessage, TicketCreate,
    TicketPriority, TicketStatus, SentimentType
)


class UserRepository:
    @staticmethod
    async def create(user: UserCreate, hashed_password: str) -> dict:
        doc = {
            "user_id": str(uuid.uuid4()),
            "username": user.username,
            "email": user.email,
            "hashed_password": hashed_password,
            "role": UserRole.USER.value,
            "is_active": True,
            "created_at": datetime.now(timezone.utc),
            "updated_at": datetime.now(timezone.utc),
        }
        await get_database().users.insert_one(doc)
        return doc

    @staticmethod
    async def find_by_email(email: str) -> Optional[dict]:
        return await get_database().users.find_one({"email": email})

    @staticmethod
    async def find_by_id(user_id: str) -> Optional[dict]:
        return await get_database().users.find_one({"user_id": user_id})

    @staticmethod
    async def get_all(limit: int = 100) -> List[dict]:
        cursor = get_database().users.find().limit(limit)
        return await cursor.to_list(length=limit)


class SessionRepository:
    @staticmethod
    async def create(session_id: str, user_id: str = None) -> dict:
        doc = {
            "session_id": session_id,
            "user_id": user_id,
            "title": "New Conversation",
            "is_pinned": False,
            "created_at": datetime.now(timezone.utc),
            "updated_at": datetime.now(timezone.utc),
        }
        await get_database().sessions.insert_one(doc)
        return doc

    @staticmethod
    async def find_by_id(session_id: str) -> Optional[dict]:
        return await get_database().sessions.find_one({"session_id": session_id})

    @staticmethod
    async def get_user_sessions(user_id: str, limit: int = 50) -> List[dict]:
        cursor = (
            get_database()
            .sessions.find({"user_id": user_id})
            .sort("updated_at", -1)
            .limit(limit)
        )
        return await cursor.to_list(length=limit)

    @staticmethod
    async def update_title(session_id: str, title: str):
        await get_database().sessions.update_one(
            {"session_id": session_id},
            {"$set": {"title": title, "updated_at": datetime.now(timezone.utc)}}
        )

    @staticmethod
    async def toggle_pin(session_id: str):
        session = await SessionRepository.find_by_id(session_id)
        if session:
            await get_database().sessions.update_one(
                {"session_id": session_id},
                {"$set": {"is_pinned": not session.get("is_pinned", False)}}
            )

    @staticmethod
    async def delete(session_id: str):
        await get_database().sessions.delete_one({"session_id": session_id})
        await get_database().messages.delete_many({"session_id": session_id})


class MessageRepository:
    @staticmethod
    async def create(session_id: str, message: dict) -> dict:
        message["session_id"] = session_id
        message["message_id"] = str(uuid.uuid4())
        message.setdefault("created_at", datetime.now(timezone.utc))
        await get_database().messages.insert_one(message)

        await get_database().sessions.update_one(
            {"session_id": session_id},
            {"$set": {"updated_at": datetime.now(timezone.utc)}}
        )
        return message

    @staticmethod
    async def get_session_messages(session_id: str, limit: int = 100) -> List[dict]:
        cursor = (
            get_database()
            .messages.find({"session_id": session_id})
            .sort("created_at", 1)
            .limit(limit)
        )
        return await cursor.to_list(length=limit)

    @staticmethod
    async def get_recent_history(session_id: str, limit: int = 20) -> List[dict]:
        cursor = (
            get_database()
            .messages.find({"session_id": session_id})
            .sort("created_at", -1)
            .limit(limit)
        )
        messages = await cursor.to_list(length=limit)
        return list(reversed(messages))


class TicketRepository:
    @staticmethod
    async def create(ticket: TicketCreate, session_id: str = None) -> dict:
        doc = {
            "ticket_id": f"TKT-{uuid.uuid4().hex[:8].upper()}",
            "email": ticket.email,
            "subject": ticket.subject,
            "description": ticket.description,
            "priority": ticket.priority.value,
            "status": TicketStatus.OPEN.value,
            "category": ticket.category,
            "session_id": session_id,
            "created_at": datetime.now(timezone.utc),
            "updated_at": datetime.now(timezone.utc),
        }
        await get_database().tickets.insert_one(doc)
        return doc

    @staticmethod
    async def find_by_id(ticket_id: str) -> Optional[dict]:
        return await get_database().tickets.find_one({"ticket_id": ticket_id})

    @staticmethod
    async def update_status(ticket_id: str, status: str):
        await get_database().tickets.update_one(
            {"ticket_id": ticket_id},
            {"$set": {"status": status, "updated_at": datetime.now(timezone.utc)}}
        )

    @staticmethod
    async def get_all(status: str = None, limit: int = 100) -> List[dict]:
        query = {}
        if status:
            query["status"] = status
        cursor = get_database().tickets.find(query).sort("created_at", -1).limit(limit)
        return await cursor.to_list(length=limit)


class FeedbackRepository:
    @staticmethod
    async def create(message_id: str, rating: int, comment: str = None) -> dict:
        doc = {
            "feedback_id": str(uuid.uuid4()),
            "message_id": message_id,
            "rating": rating,
            "comment": comment,
            "created_at": datetime.now(timezone.utc),
        }
        await get_database().feedback.insert_one(doc)
        return doc

    @staticmethod
    async def get_average_rating() -> float:
        pipeline = [
            {"$group": {"_id": None, "avg_rating": {"$avg": "$rating"}}}
        ]
        result = await get_database().feedback.aggregate(pipeline).to_list(1)
        return result[0]["avg_rating"] if result else 0.0


class AnalyticsRepository:
    @staticmethod
    async def record_conversation(session_id: str, agent: str, intent: str, response_time: float, sentiment: str):
        doc = {
            "date": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
            "session_id": session_id,
            "agent": agent,
            "intent": intent,
            "response_time": response_time,
            "sentiment": sentiment,
            "created_at": datetime.now(timezone.utc),
        }
        await get_database().analytics.insert_one(doc)

    @staticmethod
    async def get_dashboard_stats() -> dict:
        today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
        total_conversations = await get_database().analytics.distinct("session_id")
        total_messages = await get_database().messages.count_documents({})
        avg_pipeline = [
            {"$group": {"_id": None, "avg_time": {"$avg": "$response_time"}}}
        ]
        avg_result = await get_database().analytics.aggregate(avg_pipeline).to_list(1)
        avg_time = avg_result[0]["avg_time"] if avg_result else 0.0

        agent_pipeline = [
            {"$group": {"_id": "$agent", "count": {"$sum": 1}}}
        ]
        agent_results = await get_database().analytics.aggregate(agent_pipeline).to_list(50)
        agent_usage = {r["_id"]: r["count"] for r in agent_results if r["_id"]}

        sentiment_pipeline = [
            {"$group": {"_id": "$sentiment", "count": {"$sum": 1}}}
        ]
        sentiment_results = await get_database().analytics.aggregate(sentiment_pipeline).to_list(50)
        sentiment_dist = {r["_id"]: r["count"] for r in sentiment_results if r["_id"]}

        satisfaction = await FeedbackRepository.get_average_rating()

        return {
            "total_conversations": len(total_conversations),
            "total_messages": total_messages,
            "avg_response_time": round(avg_time, 2),
            "agent_usage": agent_usage,
            "sentiment_distribution": sentiment_dist,
            "satisfaction_score": round(satisfaction, 2),
        }
