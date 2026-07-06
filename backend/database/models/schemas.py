from datetime import datetime, timezone
from typing import Optional, List
from pydantic import BaseModel, Field, EmailStr
from enum import Enum


class UserRole(str, Enum):
    USER = "user"
    ADMIN = "admin"


class IntentType(str, Enum):
    BILLING = "billing"
    TECHNICAL = "technical"
    PRODUCT = "product"
    COMPLAINT = "complaint"
    FAQ = "faq"
    ESCALATION = "escalation"
    GENERAL = "general"


class SentimentType(str, Enum):
    POSITIVE = "positive"
    NEUTRAL = "neutral"
    NEGATIVE = "negative"
    FRUSTRATED = "frustrated"
    ANGRY = "angry"


class TicketPriority(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    URGENT = "urgent"


class TicketStatus(str, Enum):
    OPEN = "open"
    IN_PROGRESS = "in_progress"
    RESOLVED = "resolved"
    CLOSED = "closed"


class UserCreate(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    email: EmailStr
    password: str = Field(..., min_length=6)


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    user_id: str
    username: str
    email: str
    role: UserRole = UserRole.USER
    created_at: datetime


class TokenPair(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"


class TokenPayload(BaseModel):
    sub: str
    exp: int
    type: str = "access"


class ChatMessage(BaseModel):
    role: str
    content: str
    agent: Optional[str] = None
    intent: Optional[str] = None
    sentiment: Optional[str] = None
    sources: Optional[List[str]] = None
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1, max_length=5000)
    session_id: Optional[str] = None


class ChatResponse(BaseModel):
    response: str
    session_id: str
    agent: str
    intent: str
    sentiment: Optional[str] = None
    sources: Optional[List[str]] = None
    message_id: Optional[str] = None


class TicketCreate(BaseModel):
    email: EmailStr
    subject: str
    description: str
    priority: TicketPriority = TicketPriority.MEDIUM
    category: str = "general"


class TicketResponse(BaseModel):
    ticket_id: str
    email: str
    subject: str
    description: str
    priority: TicketPriority
    status: TicketStatus
    category: str
    created_at: datetime


class AnalyticsResponse(BaseModel):
    total_conversations: int = 0
    total_messages: int = 0
    avg_response_time: float = 0.0
    agent_usage: dict = {}
    sentiment_distribution: dict = {}
    resolved_queries: int = 0
    escalated_queries: int = 0
    satisfaction_score: float = 0.0


class FeedbackCreate(BaseModel):
    message_id: str
    rating: int = Field(..., ge=1, le=5)
    comment: Optional[str] = None


class KnowledgeUpload(BaseModel):
    filename: str
    content_type: str


class DocumentChunk(BaseModel):
    content: str
    metadata: dict = {}
    chunk_id: Optional[str] = None
