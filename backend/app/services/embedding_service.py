import requests
import numpy as np
from app.core.config import settings

def generate_embedding(text: str):
    url = "https://api.euron.one/api/v1/euri/embeddings"

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {settings.EURON_API_KEY}"
    }

    payload = {
        "input": text,
        "model": "text-embedding-3-small"
    }

    response = requests.post(url, headers=headers, json=payload)
    response.raise_for_status()

    data = response.json()
    return np.array(data["data"][0]["embedding"]).tolist()
