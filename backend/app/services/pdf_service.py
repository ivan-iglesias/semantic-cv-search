import io
from fastapi import UploadFile
from pypdf import PdfReader

class PDFService:
    @staticmethod
    async def extract_text(file: UploadFile) -> str:
        """Extrae todo el texto de un archivo PDF en memoria."""
        # Leer el contenido del archivo subido
        content = await file.read()

        # Cargar el PDF desde los bytes en memoria
        pdf_file = io.BytesIO(content)
        reader = PdfReader(pdf_file)

        text = ""
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"

        if not text.strip():
            raise ValueError("No se pudo extraer texto del PDF. ¿Es un PDF escaneado como imagen?")

        return text.strip()
