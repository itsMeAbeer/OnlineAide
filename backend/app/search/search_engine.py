from app.knowledge.embeddings import EmbeddingModel
from app.knowledge.database import KnowledgeDatabase


class SearchEngine:
    def __init__(self):
        self.embedder = EmbeddingModel()
        self.database = KnowledgeDatabase()

    def search(
        self,
        question: str,
        website: str = None,
        top_k: int = 5
    ):

        embedding = self.embedder.embed([question])[0]

        return self.database.search(
            embedding=embedding,
            website=website,
            n_results=top_k
        )