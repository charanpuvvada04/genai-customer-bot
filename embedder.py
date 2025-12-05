# embedder.py

from sentence_transformers import SentenceTransformer

class Embedder:
    def __init__(self, model_name="all-MiniLM-L6-v2"):
        """
        Load a fast, light, accurate embedding model.
        """
        self.model = SentenceTransformer(model_name)

    def embed(self, texts):
        """
        Convert text -> embeddings (lists required by Chroma)
        """
        embeddings = self.model.encode(texts)
        return [emb.tolist() for emb in embeddings]