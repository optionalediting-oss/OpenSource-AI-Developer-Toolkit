"""Small OpenAI-compatible chat-completions client.

Setup:
  python -m venv .venv
  # Windows: .venv\\Scripts\\activate
  # macOS/Linux: source .venv/bin/activate
  pip install -r requirements.txt
  copy .env.example .env  # Windows; use cp on macOS/Linux
  Edit .env, then: python chat_client.py

Use only with a provider/endpoint whose API format is OpenAI-compatible.
"""
import os
import sys
from pathlib import Path
import requests
from dotenv import load_dotenv

load_dotenv()
BASE_URL = os.getenv("AI_BASE_URL", "https://api.openai.com/v1").rstrip("/")
API_KEY = os.getenv("AI_API_KEY", "")
MODEL = os.getenv("AI_MODEL", "gpt-4o-mini")

def chat(prompt: str) -> str:
    if not API_KEY:
        raise RuntimeError("AI_API_KEY is missing. Copy .env.example to .env and configure it.")
    response = requests.post(
        f"{BASE_URL}/chat/completions",
        headers={"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"},
        json={
            "model": MODEL,
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0.7,
        },
        timeout=120,
    )
    response.raise_for_status()
    data = response.json()
    return data["choices"][0]["message"]["content"]

if __name__ == "__main__":
    prompt = " ".join(sys.argv[1:]).strip() or input("Prompt: ")
    try:
        print(chat(prompt))
    except requests.HTTPError as exc:
        print(f"API error: {exc}\n{getattr(exc.response, 'text', '')}", file=sys.stderr)
        raise SystemExit(1)
