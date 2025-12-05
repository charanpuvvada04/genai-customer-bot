# chatbot.py

from embedder import Embedder
from vector_store import VectorStore
from llm import ask_llm


def chat_with_rag(question, top_k=3):
    """
    Full RAG (Embedding → Retrieval → LLM Answer)
    """

    # Initialize components
    embedder = Embedder()
    vs = VectorStore()

    # 1️⃣ Embed the question
    q_emb = embedder.embed([question])[0]

    # 2️⃣ Find similar documents
    results = vs.similarity_search(q_emb, n_results=top_k)
    docs = results.get("documents", [[]])[0]
    context = "\n".join(docs)

    # 3️⃣ Build the LLM prompt
    prompt = f"""
Use the following context to answer the user's question:

Context:
{context}

Question:
{question}

Answer in a helpful and clear manner.
"""

    # 4️⃣ Ask the local LLM (Ollama)
    return ask_llm(prompt)