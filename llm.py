# llm.py

from langchain_community.llms import Ollama

# Load local model (ensure you have run:  ollama pull llama3.2)
llm = Ollama(
    model="llama3.2",
    temperature=0.3
)

def ask_llm(prompt: str) -> str:
    """
    Sends the prompt to the local Ollama model and returns its reply.
    """
    try:
        response = llm.invoke(prompt)
        return response.strip()
    except Exception as e:
        return f"LLM Error: {str(e)}"