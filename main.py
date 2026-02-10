from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.db.engine import get_db
import settings
from typing import Any, Dict
from google.cloud import storage

# Config GCLOUD
# PROJECT_ID     = settings.PROJECT_ID

# Configurações GCS
# GCS_BUCKET_NAME = settings.GCS_BUCKET_NAME
# GCS_FOLDER_PATH = settings.GCS_FOLDER_PATH.rstrip('/')

# try:
#     storage_client = storage.Client(PROJECT_ID)
# except Exception as e:
#     print(f"⚠️ Aviso: Não foi possível inicializar o cliente GCS: {e}")
#     storage_client = None

app = FastAPI(
    title="XPTO API",
    description="API para....",
    version="1.0.0",
    docs_url="/docs"
)

# CORS middleware - permite requisições do frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get('/')
async def healthcheck() -> Dict[str, Any]:
    return {
        "application": settings.SERVICE_NAME,
        "healthy": True,
        "environment": settings.ENVIRONMENT
    }