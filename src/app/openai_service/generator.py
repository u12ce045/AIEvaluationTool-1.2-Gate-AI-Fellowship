"""
OpenAI-backed generation and embedding service.

Provides a service-compatible interface for the previous Sarvam/Gemini style
local generator tasks without downloading any model to the machine.
"""
import os
import logging
from typing import List
from openai import OpenAI

try:
    from dotenv import load_dotenv
    load_dotenv()
except Exception:
    pass


class OpenAIGenerator:
    def __init__(self, model: str | None = None, embedding_model: str | None = None, loglevel: int = logging.INFO):
        self.model = model or os.getenv("OPENAI_GENERATION_MODEL", os.getenv("OPENAI_MODEL", "gpt-4.1-mini"))
        self.embedding_model = embedding_model or os.getenv("OPENAI_EMBEDDING_MODEL", "text-embedding-3-small")
        self.logger = logging.getLogger(__name__)
        self.logger.setLevel(loglevel)
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    def generate(self, prompt: str, max_new_tokens: int = 1024) -> str:
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
            temperature=float(os.getenv("OPENAI_TEMPERATURE", "0.2")),
            max_tokens=max_new_tokens,
        )
        return (response.choices[0].message.content or "").strip()

    # Backward-compatible method name used by old Sarvam wrapper.
    def token_completion(self, text: str) -> str:
        return self.generate(text)

    def get_embedding(self, text: str) -> List[float]:
        response = self.client.embeddings.create(
            model=self.embedding_model,
            input=text or "",
        )
        return response.data[0].embedding

    # OpenAI API does not expose token-level logprobs/perplexity reliably across chat models.
    # Return None with a clear message rather than pretending to compute it.
    def get_perplexity(self, text: str):
        return None

    def get_SLOR(self, text: str):
        return None

    def early_embedding(self, text: str):
        return self.get_embedding(text)

    # Backward-compatible no-op so existing startup code can still call load_model().
    def load_model(self, *args, **kwargs):
        return None
