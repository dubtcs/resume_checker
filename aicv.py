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

_MODEL = "llava"

def run_prompt(question: str, attachment: bytes) -> str:
    print("Running prompt.")
    response = ollama.chat(
        model=_MODEL,
        messages=[
            {
                "role": "user",
                "content": question,
                "images": [attachment],
            }
        ]
    )
    if(response.message.content):
        return response.message.content
    return ""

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