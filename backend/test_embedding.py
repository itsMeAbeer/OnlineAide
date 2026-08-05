from app.knowledge.embeddings import EmbeddingModel

model = EmbeddingModel()

vectors = model.embed([
    "Python is a programming language.",
    "Django is a web framework."
])

print(f"Generated {len(vectors)} embeddings")
print(f"Vector dimension: {len(vectors[0])}")