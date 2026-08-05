from collections import deque

from app.crawler.crawler import WebsiteCrawler


class CrawlEngine:

    def __init__(self):
        self.crawler = WebsiteCrawler()


    def crawl_website(
        self,
        start_url: str,
        max_pages: int = 10
    ):

        queue = deque([start_url])

        visited = set()

        pages = []


        while queue and len(pages) < max_pages:

            current_url = queue.popleft()


            if current_url in visited:
                continue


            visited.add(current_url)


            try:
                result = self.crawler.crawl(current_url)

                pages.append(result)


                for link in result["links"]:

                    if link not in visited:
                        queue.append(link)


            except Exception as e:
                print(
                    f"Failed crawling {current_url}: {e}"
                )


        return {
            "start_url": start_url,
            "pages_crawled": len(pages),
            "pages": pages
        }