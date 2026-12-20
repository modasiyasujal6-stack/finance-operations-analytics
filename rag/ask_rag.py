import os
from pathlib import Path
import requests
import chromadb
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent
CHROMA_PATH = str(BASE_DIR / "chroma_finance_db")
DOCS_DIR = str(BASE_DIR / "rag_docs")

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")
EMBED_MODEL = os.getenv("EMBED_MODEL", "nomic-embed-text")
QWEN_MODEL = os.getenv("QWEN_MODEL", "qwen2.5:3b")
COLLECTION_NAME = "finance_ops_rag"


def get_embedding(text: str) -> list[float]:
    resp = requests.post(
        f"{OLLAMA_URL}/api/embeddings",
        json={"model": EMBED_MODEL, "prompt": text},
        timeout=120,
    )
    resp.raise_for_status()
    return resp.json()["embedding"]


def ask_qwen(question: str, context_chunks: list[str]) -> str:
    context = "\n---\n".join(context_chunks)
    prompt = (
        "You are a Finance Ops RAG assistant. Answer strictly using the provided context. "
        "If the context does not contain the answer, say you don't know. "
        "Mention which policy or memo supports your answer.\n\n"
        f"CONTEXT:\n{context}\n\n"
        f"QUESTION: {question}\n"
        "ANSWER:"
    )
    resp = requests.post(
        f"{OLLAMA_URL}/api/generate",
        json={
            "model": QWEN_MODEL,
            "prompt": prompt,
            "stream": False,
            "options": {"temperature": 0.2},
        },
        timeout=180,
    )
    resp.raise_for_status()
    return resp.json()["response"].strip()


def main():
    client = chromadb.PersistentClient(path=CHROMA_PATH)
    collection = client.get_collection(name=COLLECTION_NAME)

    while True:
        q = input("\nAsk Finance RAG (or 'exit'): ").strip()
        if not q or q.lower() == "exit":
            break
        q_emb = get_embedding(q)
        res = collection.query(query_embeddings=[q_emb], n_results=5)
        chunks = res["documents"][0] if res.get("documents") else []
        metas = res["metadatas"][0] if res.get("metadatas") else []

        answer = ask_qwen(q, chunks)
        print("\n--- Answer ---")
        print(answer)
        if metas:
            sources = list(dict.fromkeys(m.get("source", "unknown") for m in metas))
            print("Sources:", ", ".join(sources))


if __name__ == "__main__":
    main()