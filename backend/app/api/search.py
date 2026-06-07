import requests
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.services.ollama_service import OllamaService
from app.services.qdrant_service import QdrantService
from app.core.config import settings

router = APIRouter(prefix="/search", tags=["Búsqueda RAG"])

# Definimos el esquema de lo que esperamos recibir del frontend
class QueryRequest(BaseModel):
    question: str

@router.post("")
def search_cvs(payload: QueryRequest):
    try:
        # 1. Convertir la pregunta del usuario en un vector
        query_vector = OllamaService.get_embedding(payload.question)

        # 2. Buscar en Qdrant los 3 fragmentos de CV más relevantes
        raw_results = QdrantService.search_similar(query_vector, limit=3)

        if not raw_results:
            return {"answer": "No he encontrado ningún currículum en la base de datos.", "sources": []}

        # 3. Extraer el texto de los CVs encontrados y armar las fuentes
        context_texts = []
        sources = []

        for idx, hit in enumerate(raw_results):
            text_chunk = hit.payload.get("text_original", "")
            filename = hit.payload.get("filename", f"Documento_{idx}")

            context_texts.append(f"--- Inicio fragmento de {filename} ---\n{text_chunk}\n--- Fin fragmento ---")
            sources.append({"filename": filename, "score": hit.score})

        context_for_llm = "\n\n".join(context_texts)

        # 4. Construir el Prompt para el LLM
        prompt = (
            "Eres un asistente experto en recursos humanos y reclutamiento técnico.\n"
            "Tu tarea es responder a la pregunta del usuario utilizando ÚNICAMENTE la información de los currículums provistos en el contexto.\n"
            "Si el contexto no contiene la respuesta, di claramente que no dispones de esa información.\n"
            "Responde siempre en español de forma profesional, clara y estructurada.\n\n"
            f"CONTEXTO DE LOS CURRÍCULUMS:\n{context_for_llm}\n\n"
            f"PREGUNTA DEL USUARIO: {payload.question}\n\n"
            "RESPUESTA:"
        )

        # 5. Llamar a Ollama para generar la respuesta redactada
        response = requests.post(
            f"{settings.OLLAMA_URL}/api/generate",
            json={
                "model": "qwen2.5:3b",
                "prompt": prompt,
                "stream": False
            }
        )
        response.raise_for_status()
        answer = response.json().get("response", "")

        return {
            "answer": answer,
            "sources": sources
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error en el proceso RAG: {str(e)}")
