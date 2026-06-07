import requests
from app.core.config import settings

class OllamaService:
    @staticmethod
    def get_embedding(text: str) -> list[float]:
        response = requests.post(
            f"{settings.OLLAMA_URL}/api/embeddings",
            json={"model": "nomic-embed-text", "prompt": text}
        )
        response.raise_for_status()
        return response.json()["embedding"]
