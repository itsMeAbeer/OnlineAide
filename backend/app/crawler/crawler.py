import requests

from bs4 import BeautifulSoup

from urllib.parse import urljoin, urlparse

from app.utils.url import normalize_url

from app.utils.text import clean_text



class WebsiteCrawler:


    def extract_text(self, soup):

        # Remove unnecessary elements

        for tag in soup(
            [
                "script",
                "style",
                "nav",
                "footer",
                "header"
            ]
        ):
            tag.decompose()


        text = soup.get_text(
            separator=" ",
            strip=True
        )


        return text



    def crawl(self, url: str):

        response = requests.get(
            url,
            timeout=10,
            headers={
                "User-Agent": "OnlineAide/0.1"
            }
        )


        response.raise_for_status()


        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )


        title = (
            soup.title.string.strip()
            if soup.title and soup.title.string
            else "No Title"
        )


        content = clean_text(
            self.extract_text(soup)
        )


        base_domain = urlparse(url).netloc


        links = set()


        for tag in soup.find_all("a", href=True):

            absolute_url = urljoin(
                url,
                tag["href"]
            )


            absolute_url = normalize_url(
                absolute_url
            )


            parsed = urlparse(
                absolute_url
            )


            if parsed.netloc != base_domain:
                continue


            if parsed.scheme not in (
                "http",
                "https"
            ):
                continue


            links.add(
                absolute_url
            )


        return {

            "url": url,

            "title": title,

            "status": response.status_code,

            "content": content,

            "links": sorted(links)
        }