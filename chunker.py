# chunker.py
import os
from typing import List, Tuple
from pypdf import PdfReader
import re

def extract_text_from_pdf(path: str) -> str:
    reader = PdfReader(path)
    texts = []
    for page in reader.pages:
        try:
            texts.append(page.extract_text() or "")
        except Exception:
            pass
    return "\n".join(texts)

def extract_text_from_txt(path: str) -> str:
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        return f.read()

def clean_text(text: str) -> str:
    # Basic cleaning
    text = re.sub(r"\s+", " ", text)
    return text.strip()

def chunk_text(text: str, chunk_size: int = 500, overlap: int = 100) -> List[Tuple[str,int,int]]:
    """
    Returns list of (chunk_text, start_char, end_char)
    """
    chunks = []
    start = 0
    text_len = len(text)
    while start < text_len:
        end = min(start + chunk_size, text_len)
        chunk = text[start:end].strip()
        if chunk:
            chunks.append((chunk, start, end))
        start = end - overlap
        if start < 0:
            start = 0
        if start >= text_len:
            break
    return chunks

def load_and_chunk_file(path: str, chunk_size: int = 500, overlap: int = 100):
    ext = os.path.splitext(path)[1].lower()
    if ext == ".pdf":
        raw = extract_text_from_pdf(path)
    elif ext in [".txt", ".md"]:
        raw = extract_text_from_txt(path)
    else:
        # treat as text (you can extend: html parsing, docx, etc.)
        raw = extract_text_from_txt(path)
    text = clean_text(raw)
    return chunk_text(text, chunk_size=chunk_size, overlap=overlap)

if __name__ == "__main__":
    # quick local test
    path = "data/example.pdf"
    if os.path.exists(path):
        chunks = load_and_chunk_file(path)
        print(f"Chunks: {len(chunks)}")
        print(chunks[0])