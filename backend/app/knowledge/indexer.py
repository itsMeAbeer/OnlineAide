import uuid

from app.knowledge.chunker import chunk_text
from app.knowledge.embeddings import EmbeddingModel
from app.knowledge.database import KnowledgeDatabase


class WebsiteIndexer:

    def __init__(self):
        self.embedding_model = EmbeddingModel()
        self.database = KnowledgeDatabase()

    def index_pages(self, website, pages):

        total_chunks = 0

        for page in pages:

            chunks = chunk_text(page["content"])

            embeddings = self.embedding_model.embed(chunks)

            ids = [str(uuid.uuid4()) for _ in chunks]

            metadatas = [
                {
                    "website": website,
                    "url": page["url"],
                    "title": page["title"]
                }
                for _ in chunks
            ]

            print("Saving", len(ids), "chunks")
            self.database.add_chunks(
                ids=ids,
                documents=chunks,
                embeddings=embeddings,
                metadatas=metadatas
            )
            print("Saved successfully")

            total_chunks += len(chunks)

        return {
            "pages_indexed": len(pages),
            "chunks_created": total_chunks
        }