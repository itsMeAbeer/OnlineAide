from app.knowledge.indexer import WebsiteIndexer

pages = [
    {
        "url": "https://example.com",
        "title": "Example",
        "content": """
        Python is a programming language.
        Python is used for AI.
        Python is used for web development.
        """
    }
]

indexer = WebsiteIndexer()

result = indexer.index_pages(pages)

print(result)