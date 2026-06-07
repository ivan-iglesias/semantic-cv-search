FROM python:3.11-slim

# Trabajamos desde la raíz del contenedor
WORKDIR /

# Instalar dependencias
COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Copiamos la carpeta app entera dentro de la raíz
COPY app /app

# Ahora sí, app.main:app existirá perfectamente desde la raíz /
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
