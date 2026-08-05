from app.knowledge.database import KnowledgeDatabase
from app.knowledge.embeddings import EmbeddingModel

db = KnowledgeDatabase()
model = EmbeddingModel()

text = "Python is used for web development."

embedding = model.embed([text])[0]

db.add_chunks(
    ids=["1"],
    documents=[text],
    embeddings=[embedding],
    metadatas=[
        {
            "url": "https://python.org/about/apps"
        }
    ]
)

results = db.search(embedding)

print(results["documents"])
print(results["metadatas"])