import os
from pathlib import Path
from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    APP_NAME: str = "Multi-Agent AI Customer Support"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True

    GEMINI_API_KEY: str = ""
    GEMINI_MODEL: str = "gemini-2.0-flash"

    MONGODB_URL: str = "mongodb://localhost:27017"
    MONGODB_DB_NAME: str = "customer_support_ai"

    REDIS_URL: str = "redis://localhost:6379/0"

    VECTOR_STORE_PATH: str = str(Path(__file__).parent.parent.parent / "vectorstore_index")
    KNOWLEDGE_BASE_DIR: str = str(Path(__file__).parent.parent.parent / "knowledge_base")
    CHUNK_SIZE: int = 500
    CHUNK_OVERLAP: int = 50
    TOP_K_RESULTS: int = 5

    SECRET_KEY: str = "change-this-to-a-secure-random-string-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60
    REFRESH_TOKEN_EXPIRE_DAYS: int = 30

    CORS_ORIGINS: list = ["http://localhost:3000", "http://localhost:5173"]

    SENTIMENT_THRESHOLD: float = 0.7

    LOG_LEVEL: str = "INFO"

    model_config = {"env_file": ".env", "extra": "ignore"}


settings = Settings()
