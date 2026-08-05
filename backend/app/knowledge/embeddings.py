from sentence_transformers import SentenceTransformer


class EmbeddingModel:
    def __init__(self):
        # Loads once and reuses the model
        self.model = SentenceTransformer("all-MiniLM-L6-v2")

    def embed(self, texts: list[str]) -> list[list[float]]:
        return self.model.encode(
            texts,
            convert_to_numpy=True
        ).tolist()