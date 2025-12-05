# vector_store.py

import os
import uuid
from typing import List, Dict
import chromadb

CHROMA_DIR = os.path.join(os.getcwd(), "chroma_db")


class VectorStore:
    def __init__(self, persist_directory: str = CHROMA_DIR):
        """
        Initialize Chroma persistent client using the NEW API.
        """
        os.makedirs(persist_directory, exist_ok=True)

        # New Chroma API
        self.client = chromadb.PersistentClient(path=persist_directory)

        # Main collection
        self.collection = self.client.get_or_create_collection(
            name="customer_docs",
            metadata={"hnsw:space": "cosine"}
        )

    def get_or_create_collection(self, name="customer_docs"):
        """
        Ensure a collection exists, return it.
        """
        try:
            return self.client.get_collection(name)
        except Exception:
            return self.client.create_collection(
                name=name,
                metadata={"hnsw:space": "cosine"}
            )

    def upsert_documents(self, metadatas: List[Dict], documents: List[str], embeddings: List):
        """
        Add or update documents in Chroma.
        """
        collection = self.get_or_create_collection()

        ids = [str(uuid.uuid4()) for _ in documents]

        collection.add(
            ids=ids,
            documents=documents,
            metadatas=metadatas,
            embeddings=embeddings
        )

    def query(self, query_embedding, n_results: int = 5):
        """
        Query documents using vector similarity search.
        """
        collection = self.get_or_create_collection()

        # Convert numpy array -> list only if needed
        if hasattr(query_embedding, "tolist"):
            query_embedding = query_embedding.tolist()

        results = collection.query(
            query_embeddings=[query_embedding],
            n_results=n_results
        )

        return results

    def similarity_search(self, text_embedding, n_results=5):
        return self.query(text_embedding, n_results)


if __name__ == "__main__":
    vs = VectorStore()
    print("ChromaDB is ready at:", CHROMA_DIR)