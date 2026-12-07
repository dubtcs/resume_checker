# AI Comms

import subprocess
import time
import urllib.error
import urllib.request
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import requests
import ollama

# ollama pull llama3.2:3b
# ollama pull llama3.2-vision

_MODEL = "llama3.2-vision"

def run_prompt(documents: list[str], question: str, prompt: str) -> str:
    embedding_model = SentenceTransformer(
        "sentence-transformers/all-MiniLM-L6-v2"
    )
    embeddings = embedding_model.encode(
        documents,
        normalize_embeddings=True
    )

    dimension = embeddings.shape[1]
    index = faiss.IndexFlatIP(dimension)

    index.add(
        np.array(embeddings, dtype="float32")
    )

    def retrieve_documents(question, top_k=2):
        query_embedding = embedding_model.encode(
            [question],
            normalize_embeddings=True
        )
        scores, indices = index.search(
            np.array(query_embedding, dtype="float32"),
            top_k
        )

        results = []
        for i, score in zip(indices[0], scores[0]):
            results.append({
                "text": documents[i],
                "similarity": float(score)
            })
        return results
    
    results = retrieve_documents(question)

    results_1 = retrieve_documents(question, top_k=1)
    results_2 = retrieve_documents(question, top_k=2)
    results_3 = retrieve_documents(question, top_k=3)

    r = [results, results_1, results_2, results_3]

    context = "\n".join(
        [item["text"] for item in results]
    )

    prompt = f"""{prompt}\nCONTEXT:\n{context}\nQUESTION:\n{question}"""

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3.2:3b",
            "prompt": prompt,
            "stream": False
        }
    )

    return response.json()["response"]

def start(host: str = "http://localhost:11434", timeout_s: float = 10.0) -> bool:
    print("Starting agent.")

    def shit_running() -> bool:
        try:
            with urllib.request.urlopen(host, timeout=1.0):
                return True
        except (urllib.error.URLError, TimeoutError):
            return False
        
    if shit_running():
        return True

    subprocess.Popen( # type: ignore
        ["ollama", "serve"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        start_new_session=True,
    )
    # ollama.pull("llama3.2:3b")

    deadline = time.monotonic() + timeout_s
    while time.monotonic() < deadline:
        if shit_running():
            return True
        time.sleep(0.25)

    return shit_running()