from fastapi import APIRouter

from app.crawler.engine import CrawlEngine
from app.schemas.crawl import CrawlRequest, CrawlResponse

router = APIRouter(
    prefix="/crawl",
    tags=["Crawler"]
)

engine = CrawlEngine()


@router.post(
    "",
    response_model=CrawlResponse
)
async def crawl(request: CrawlRequest):

    return engine.crawl_website(
        str(request.url),
        request.max_pages
    )