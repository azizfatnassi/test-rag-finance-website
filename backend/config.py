import os
from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import List

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

class Settings(BaseSettings):
    # Ollama Configuration
    OLLAMA_BASE_URL: str = "http://127.0.0.1:11434"
    LLM_MODEL: str = "phi3"
    EMBEDDING_MODEL: str = "nomic-embed-text"
    
    # Optional OpenAI (au cas où)
    OPENAI_API_KEY: str = ""
    
    CHROMA_PERSIST_DIR: str = os.path.join(BASE_DIR, "chroma_db")
    MODELS_DIR: str = os.path.join(BASE_DIR, "models")
    DATA_DIR: str = os.path.join(BASE_DIR, "data")
    KB_DIR: str = os.path.join(BASE_DIR, "knowledge_base")
    CORS_ORIGINS: List[str] = ["http://localhost:5173"]

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
