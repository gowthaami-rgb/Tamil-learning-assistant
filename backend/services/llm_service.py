"""
LLM Service — wraps Ollama for local inference.
Falls back gracefully if Ollama is not running.
"""
import httpx
import json
from loguru import logger
from core.config import settings

class LLMService:
    def __init__(self):
        self.base_url = settings.OLLAMA_BASE_URL
        self.model = settings.OLLAMA_MODEL
        self.timeout = httpx.Timeout(300.0)

    async def generate(self, system_prompt: str, user_message: str) -> str:
        """Generate a response using the local Ollama LLM."""
        payload = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": system_prompt + "\nRespond concisely.Keep notes brief_max 3 key points."},
                {"role": "user", "content": user_message},
            ],
            "stream": False,
            "options": {
                "temperature": 0.7,
                "top_p": 0.9,
                "num_predict": 2000,
                "num_ctx": 4096,
            },
        }
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            try:
                resp = await client.post(
                    f"{self.base_url}/api/chat",
                    json=payload,
                )
                resp.raise_for_status()
                data = resp.json()
                return data["message"]["content"]
            except httpx.ConnectError:
                raise RuntimeError(
                    "Ollama is not running. Start it with: ollama serve"
                )
            except httpx.HTTPStatusError as e:
                raise RuntimeError(f"Ollama HTTP error: {e.response.text}")

    async def generate_structured(self, prompt: str, output_schema: str) -> str:
        """Generate structured JSON output from the LLM."""
        system = f"""You are a helpful assistant that outputs ONLY valid JSON.
No explanations, no markdown, no extra text. Only pure JSON.
Schema: {output_schema}"""
        return await self.generate(system, prompt)

    async def is_available(self) -> bool:
        """Check if Ollama is running and the model is available."""
        async with httpx.AsyncClient(timeout=httpx.Timeout(5.0)) as client:
            try:
                resp = await client.get(f"{self.base_url}/api/tags")
                models = resp.json().get("models", [])
                available = [m["name"].split(":")[0] for m in models]
                if self.model.split(":")[0] not in available:
                    logger.warning(
                        f"Model '{self.model}' not found. Available: {available}. "
                        f"Run: ollama pull {self.model}"
                    )
                    return False
                return True
            except Exception:
                return False

    async def list_models(self) -> list[str]:
        """List all locally available Ollama models."""
        async with httpx.AsyncClient(timeout=httpx.Timeout(5.0)) as client:
            try:
                resp = await client.get(f"{self.base_url}/api/tags")
                models = resp.json().get("models", [])
                return [m["name"] for m in models]
            except Exception:
                return []