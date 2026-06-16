from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from loguru import logger

from src.api.routes import router

app = FastAPI(
    title="SentimentInsight API",
    description="Microsserviço de análise de sentimento via LLM",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router, prefix="/v1")


@app.on_event("startup")
async def startup() -> None:
    logger.info("SentimentInsight API iniciada")
