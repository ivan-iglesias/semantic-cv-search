from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    OLLAMA_URL: str = "http://ollama_local:11434"
    QDRANT_URL: str = "http://qdrant_local:6333"

    class Config:
        env_file = ".env"

settings = Settings()
