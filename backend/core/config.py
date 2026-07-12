import ssl
ssl._create_default_https_context = ssl._create_unverified_context
from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    # App
    APP_NAME: str = "Tamil Learning Assistant"
    DEBUG: bool = False
    ALLOWED_ORIGINS: List[str] = [
        "http://localhost:3000",
        "http://localhost:5173",
        "https://your-app.vercel.app",
    ]

    # JWT
    SECRET_KEY: str = "change-me-to-a-long-random-secret"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440  # 24 hours

    # MongoDB
    MONGODB_URI: str = "mongodb://localhost:27017"
    DB_NAME: str = "tamil_learning"

    # Ollama (local LLM)
    OLLAMA_BASE_URL: str = "http://localhost:11434"
    OLLAMA_MODEL: str = "llama3"          # llama3 | mistral | phi3 | tinyllama

    # Embeddings
    EMBEDDING_MODEL: str = "all-MiniLM-L6-v2"  # or BAAI/bge-small-en-v1.5

    # ChromaDB
    CHROMA_PERSIST_DIR: str = "./chroma_db"
    CHROMA_COLLECTION: str = "tamil_learning_docs"

    # File uploads
    UPLOAD_DIR: str = "../uploads"
    MAX_FILE_SIZE_MB: int = 50
    ALLOWED_FILE_TYPES: List[str] = [".pdf", ".png", ".jpg", ".jpeg", ".txt", ".docx"]

    # RAG
    CHUNK_SIZE: int = 500
    CHUNK_OVERLAP: int = 50
    TOP_K_RESULTS: int = 5

    # Speech
    WHISPER_MODEL: str = "base"   # tiny | base | small | medium

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
