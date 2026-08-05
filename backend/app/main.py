from fastapi import FastAPI

from app.api.crawler import router as crawler_router
from backend.app.api.loader import router as indexer_router
from app.api.chat import router as chat_router

app = FastAPI(
    title="OnlineAide",
    description="AI Website Knowledge Agent",
    version="0.1.0"
)

app.include_router(crawler_router)
app.include_router(indexer_router)
app.include_router(chat_router)


@app.get("/")
async def root():
    return {
        "project": "OnlineAide",
        "status": "running"
    }


@app.get("/health")
async def health():
    return {
        "status": "healthy"
    }