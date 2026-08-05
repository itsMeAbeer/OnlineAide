from fastapi import APIRouter

from pydantic import BaseModel

from app.crawler.engine import CrawlEngine
from app.knowledge.indexer import WebsiteIndexer

router = APIRouter()


class IndexRequest(BaseModel):
    url: str
    max_pages: int = 5


@router.post("/index")
def index_website(request: IndexRequest):

    crawler = CrawlEngine()
    pages = crawler.crawl_website(
        request.url,
        request.max_pages
    )

    indexer = WebsiteIndexer()

    result = indexer.index_pages(
        request.url,
        pages["pages"]
    )

    return {
        "website": request.url,
        **result
    }