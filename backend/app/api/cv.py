from fastapi import APIRouter, UploadFile, File
from app.services.pdf_service import PDFService
from app.services.ollama_service import OllamaService
from app.services.qdrant_service import QdrantService

router = APIRouter(prefix="/cv", tags=["CVs"])

@router.post("/upload")
async def upload_cv(file: UploadFile = File(...)):
    # 1. Leer el PDF
    text = await PDFService.extract_text(file)

    # 2. Generar el vector con Ollama
    vector = OllamaService.get_embedding(text)

    # 3. Guardar en Qdrant con sus metadatos
    metadata = {"filename": file.filename, "text_original": text}
    QdrantService.save_vector(vector, metadata)

    return {"status": "success", "message": f"CV {file.filename} indexado correctamente"}
