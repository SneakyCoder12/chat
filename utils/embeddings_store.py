import os, json
import numpy as np
from pathlib import Path
from .openai_client import embed_texts

VSTORE_PATH = Path(__file__).parent.parent / "rag" / "vectors.json"


def _ensure_store():
    """Ensure vector store file exists."""
    if not VSTORE_PATH.exists():
        VSTORE_PATH.parent.mkdir(parents=True, exist_ok=True)
        VSTORE_PATH.write_text(json.dumps({"docs": []}))


def index_documents(docs):
    """
    docs: list of {"id": str, "text": str, "meta": {...}}
    """
    _ensure_store()
    store = json.loads(VSTORE_PATH.read_text())

    texts = [d["text"] for d in docs]


    embeddings = embed_texts(texts)

    for d, emb in zip(docs, embeddings):
        store["docs"].append({
            "id": d["id"],
            "text": d["text"],
            "meta": d.get("meta", {}),
            "embedding": emb
        })

    VSTORE_PATH.write_text(json.dumps(store))


def cosine_sim(a, b):
    a = np.array(a); b = np.array(b)
    if np.linalg.norm(a) == 0 or np.linalg.norm(b) == 0:
        return 0.0
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))


def query(text, top_k=3):
    """Return top K most similar docs for given query text."""
    _ensure_store()
    store = json.loads(VSTORE_PATH.read_text())

    if not store["docs"]:
        return []


    emb = embed_texts([text])[0]

    scored = []
    for doc in store["docs"]:
        score = cosine_sim(emb, doc["embedding"])
        scored.append((score, doc))

    scored.sort(key=lambda x: x[0], reverse=True)

    return [d for score, d in scored[:top_k]]
