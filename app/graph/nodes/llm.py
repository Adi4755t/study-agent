from openai import OpenAI
from app.config import OPENROUTER_API_KEY, OPENROUTER_BASE_URL

_client = None
MODEL = "mistralai/mistral-7b-instruct"

def get_client():
    global _client
    if _client is None:
        _client = OpenAI(
            api_key=OPENROUTER_API_KEY,
            base_url=OPENROUTER_BASE_URL
        )
    return _client


def call_llm(prompt: str):
    client = get_client()
    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
    )
    return response.choices[0].message.content.strip()
