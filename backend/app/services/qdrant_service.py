import uuid
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct
from app.core.config import settings

class QdrantService:
    # Inicializamos el cliente de Qdrant apuntando al contenedor docker
    client = QdrantClient(url=settings.QDRANT_URL)
    COLLECTION_NAME = "cvs_collection"

    @classmethod
    def init_collection(cls):
        """Crea la colección si no existe. El modelo 'nomic-embed-text' usa 768 dimensiones."""
        if not cls.client.collection_exists(cls.COLLECTION_NAME):
            cls.client.create_collection(
                collection_name=cls.COLLECTION_NAME,
                vectors_config=VectorParams(size=768, distance=Distance.COSINE),
            )

    @classmethod
    def save_vector(cls, vector: list[float], metadata: dict):
        """Guarda el vector y sus metadatos (payload) en Qdrant."""
        # Nos aseguramos de que la colección exista
        cls.init_collection()

        # Generamos un ID único para este punto matemático
        point_id = str(uuid.uuid4())

        cls.client.upsert(
            collection_name=cls.COLLECTION_NAME,
            points=[
                PointStruct(
                    id=point_id,
                    vector=vector,
                    payload=metadata
                )
            ]
        )

    @classmethod
    def search_similar(cls, query_vector: list[float], limit: int = 3):
        """Busca los vectores más cercanos en la base de datos."""
        cls.init_collection()

        search_result = cls.client.search(
            collection_name=cls.COLLECTION_NAME,
            query_vector=query_vector,
            limit=limit
        )
        return search_result
