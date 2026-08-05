from pydantic import BaseModel, HttpUrl


class CrawlRequest(BaseModel):
    url: HttpUrl
    max_pages: int = 10


class PageResult(BaseModel):
    url: str
    title: str
    status: int
    content: str
    links: list[str]


class CrawlResponse(BaseModel):
    start_url: str
    pages_crawled: int
    pages: list[PageResult]