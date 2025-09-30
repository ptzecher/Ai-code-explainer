# app/providers/openai_provider.py
import os, json, httpx, asyncio
from .base import LLMProvider

OPENAI_URL = "https://api.openai.com/v1/chat/completions"

class OpenAIProvider(LLMProvider):
    def __init__(self, model: str | None = None, temperature: float = 0.2):
        self.model = model or os.getenv("OPENAI_MODEL", "gpt-4o-mini")
        self.temperature = temperature
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise RuntimeError("OPENAI_API_KEY is not set")
        self.headers = {"Authorization": f"Bearer {api_key}"}

    async def _request(self, payload, retries=3, base_delay=0.75):
        async with httpx.AsyncClient(timeout=60) as client:
            for attempt in range(retries + 1):
                r = await client.post(OPENAI_URL, headers=self.headers, json=payload)
                if r.status_code < 400:
                    return r
                if r.status_code in (429, 500, 502, 503, 504) and attempt < retries:
                    await asyncio.sleep(base_delay * (2 ** attempt))  # exponential backoff
                    continue
                r.raise_for_status()

    async def complete_json(self, system: str, prompt: str):
        payload = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": system},
                {"role": "user", "content": prompt},
            ],
            "temperature": self.temperature,
            "response_format": {"type": "json_object"},
            "max_tokens": 400,  # keep responses compact
        }
        r = await self._request(payload)
        content = r.json()["choices"][0]["message"]["content"]
        return json.loads(content)
