from urllib.parse import urlparse, urlunparse


def normalize_url(url: str) -> str:
    parsed = urlparse(url)

    # remove fragment
    parsed = parsed._replace(fragment="")

    # remove trailing slash except root
    path = parsed.path

    if path != "/" and path.endswith("/"):
        path = path[:-1]

    parsed = parsed._replace(path=path)

    return urlunparse(parsed)