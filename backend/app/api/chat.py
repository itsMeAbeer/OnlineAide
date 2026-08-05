from fastapi import APIRouter
from pydantic import BaseModel

from app.search.search_engine import SearchEngine
from app.ai.llm import LLM

router = APIRouter()

search_engine = SearchEngine()
llm = LLM()


class ChatRequest(BaseModel):
    website: str
    question: str


@router.post("/chat")
def chat(request: ChatRequest):

    results = search_engine.search(
        question=request.question,
        website=request.website,
        top_k=3
    )

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]

    answer = llm.answer(
        request.question,
        documents
    )

    # Remove duplicate sources
    seen = set()
    unique_sources = []

    for metadata in metadatas:
        if metadata["url"] not in seen:
            seen.add(metadata["url"])
            unique_sources.append(metadata)

    return {
        "answer": answer,
        "sources": unique_sources
    }