import requests
from app.core.config import settings


def ask_llm(question: str, context: str) -> str:
    """
    Sends question + context to Euron LLM and returns answer
    """

    url = "https://api.euron.one/api/v1/euri/chat/completions"

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {settings.EURON_API_KEY}"
    }

    payload = {
        "model": "gpt-4.1-nano",
        "messages": [
            {
                "role": "system",
                "content": (
                    "You are a document-based assistant. "
                    "Answer ONLY using the provided context. "
                    "If the answer is not in the context, say so clearly."
                )
            },
            {
                "role": "user",
                "content": f"Context:\n{context}\n\nQuestion:\n{question}"
            }
        ],
        "temperature": 0.2,
        "max_tokens": 600
    }

    response = requests.post(url, headers=headers, json=payload)
    response.raise_for_status()

    data = response.json()

    return data["choices"][0]["message"]["content"]
