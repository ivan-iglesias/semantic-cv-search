# Semantic CV Search

Motor de búsqueda semántica e indexación automatizada de currículums en formato PDF. El sistema utiliza una arquitectura **RAG (Retrieval-Augmented Generation)** completamente local para analizar perfiles profesionales y responder preguntas complejas basándose en el talento almacenado.

## Stack Tecnológico
* **Backend:** FastAPI (Python 3.11) & Uvicorn
* **Base de Datos Vectorial:** Qdrant
* **Orquestación de IA (Local):** Ollama
  * *Embeddings:* `nomic-embed-text`
  * *LLM (Generación):* `qwen2.5:3b`
* **Despliegue:** Docker & Docker Compose

## Estructura del Proyecto

```text
mi-proyecto-rag/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py                 # Punto de entrada de FastAPI
│   │   │
│   │   ├── api/                    # Enrutadores / Endpoints de la API
│   │   │   ├── __init__.py
│   │   │   ├── cv.py               # Endpoints para subir, listar y borrar CVs
│   │   │   └── search.py           # Endpoints para la búsqueda semántica y preguntas
│   │   │
│   │   ├── services/               # Lógica de negocio e integraciones
│   │   │   ├── __init__.py
│   │   │   ├── pdf_service.py      # Extracción y limpieza de texto de PDFs
│   │   │   ├── ollama_service.py   # Conexión con Ollama (Embeddings y Chat)
│   │   │   └── qdrant_service.py   # Conexión con Qdrant (Guardar vectores y buscar)
│   │   │
│   │   └── core/                   # Configuración global
│   │       ├── __init__.py
│   │       └── config.py           # Gestión de variables de entorno (OLLAMA_URL, etc.)
│   │
│   ├── Dockerfile
│   └── requirements.txt
│
├── docker-compose.yml
└── .gitignore
```

## Arquitectura del Sistema

1. **Indexación (`POST /cv/upload`):** Se extrae el texto del PDF, se generan sus vectores semánticos con Ollama y se almacena el vector junto con el texto plano (payload) en Qdrant.
2. **Búsqueda Semántica (`POST /search`):** Se vectoriza la consulta del usuario, Qdrant busca los CVs con mayor similitud matemática y el LLM local redacta una respuesta justificada con las fuentes encontradas.

## Cómo arrancar el proyecto

1. **Clonar el repositorio y arrancar los contenedores:**
```bash
docker compose up -d --build
```

2. **Descargar los modelos** necesarios en Ollama:

```
# Modelo para generar los vectores (Embeddings)
docker exec -it ollama_local ollama pull nomic-embed-text

# Modelo para redactar las respuestas (LLM)
docker exec -it ollama_local ollama pull qwen2.5:3b
```

3. **Accede a la documentación** interactiva en tu navegador:

`http://localhost:8000/docs`

## Gestión de Modelos

Por defecto, los contenedores de Ollama se levantan completamente vacíos desde Docker Hub.

**Comandos**

- **`ollama pull`**: Descarga el modelo de internet en segundo plano y lo almacena en el contenedor.

  ```bash
  docker exec -it ollama_local ollama pull qwen2.5:3b
  ```

- **`ollama run`**: Descarga el modelo (si no existe) y abre inmediatamente un chat interactivo en la terminal.

  ```bash
  docker exec -it ollama_local ollama run qwen2.5:3b
  ```

- **`ollama list`**: Lista los modelos guardados en la máquina, su tamaño en disco y cuándo se modificaron.

  ```bash
  docker exec -it ollama_local ollama list
  ```

- **`ollama rm`**: Borra un modelo del contenedor para recuperar espacio en tu disco duro.

  ```bash
  docker exec -it ollama_local ollama rm llama3
  ```
