import chromadb
from pathlib import Path


class KnowledgeDatabase:

    def __init__(self):
        db_path = Path("knowledge_db").resolve()
        print("Chroma DB Path:", db_path)

        self.client = chromadb.PersistentClient(path=str(db_path))

        self.collection = self.client.get_or_create_collection(
            name="website_knowledge"
        )

        print("Documents in collection:", self.collection.count())

    def clear(self):
        self.client.delete_collection("website_knowledge")

        self.collection = self.client.get_or_create_collection(
            name="website_knowledge"
        )

    def add_chunks(
        self,
        ids,
        documents,
        embeddings,
        metadatas
    ):
        self.collection.add(
            ids=ids,
            documents=documents,
            embeddings=embeddings,
            metadatas=metadatas
        )

    def search(
        self,
        embedding,
        website=None,
        n_results=5
    ):

        if website:
            return self.collection.query(
                query_embeddings=[embedding],
                n_results=n_results,
                where={
                    "website": website
                }
            )

        return self.collection.query(
            query_embeddings=[embedding],
            n_results=n_results
        )