from fastapi import APIRouter

from app.schemas.ask import AskRequest
from app.search.search_engine import SearchEngine
from app.ai.llm import LLM

router = APIRouter()

search = SearchEngine()
llm = LLM()


@router.post("/ask")
def ask(request: AskRequest):

    results = search.search(
        question=request.question,
        website=request.website,
        top_k=request.top_k
    )

    documents = results["documents"][0]
    sources = results["metadatas"][0]

    answer = llm.answer(
        request.question,
        documents
    )

    return {
        "answer": answer,
        "sources": sources
    }