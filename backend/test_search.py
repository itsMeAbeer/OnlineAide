from pprint import pprint

from app.search.search_engine import SearchEngine

search = SearchEngine()

results = search.search(
    "What is Python used for?"
)

pprint(results)