from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase
from backend.config.settings import settings
import logging

logger = logging.getLogger(__name__)

_client: AsyncIOMotorClient = None
_db: AsyncIOMotorDatabase = None


async def connect_database():
    global _client, _db
    try:
        _client = AsyncIOMotorClient(settings.MONGODB_URL)
        _db = _client[settings.MONGODB_DB_NAME]

        await _db.users.create_index("email", unique=True)
        await _db.users.create_index("user_id", unique=True)
        await _db.sessions.create_index("session_id", unique=True)
        await _db.sessions.create_index("user_id")
        await _db.messages.create_index("session_id")
        await _db.messages.create_index("created_at")
        await _db.tickets.create_index("ticket_id", unique=True)
        await _db.tickets.create_index("status")
        await _db.tickets.create_index("created_at")
        await _db.feedback.create_index("message_id")
        await _db.analytics.create_index("date")

        logger.info("Connected to MongoDB successfully")
    except Exception as e:
        logger.error(f"Failed to connect to MongoDB: {e}")
        raise


async def close_database():
    global _client
    if _client:
        _client.close()
        logger.info("Disconnected from MongoDB")


def get_database() -> AsyncIOMotorDatabase:
    global _db
    if _db is None:
        raise RuntimeError("Database not initialized. Call connect_database() first.")
    return _db
