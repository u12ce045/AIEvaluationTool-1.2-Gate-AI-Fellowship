"""
OpenAI-backed translation service.

This replaces the earlier Sarvam/local translation implementation while keeping a
small, service-friendly interface that other modules can call.
"""
import os
import logging
from openai import OpenAI

try:
    from dotenv import load_dotenv
    load_dotenv()
except Exception:
    pass


class OpenAITranslator:
    def __init__(self, model: str | None = None, loglevel: int = logging.INFO):
        self.model = model or os.getenv("OPENAI_TRANSLATION_MODEL", os.getenv("OPENAI_MODEL", "gpt-4.1-mini"))
        self.logger = logging.getLogger(__name__)
        self.logger.setLevel(loglevel)
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    def translate(self, input_text: str, target_language: str = "en") -> str:
        if not input_text:
            return input_text
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a precise translation engine. Translate the user text faithfully "
                        "to the requested target language. Preserve meaning, numbers, names, and formatting. "
                        "Return only the translated text, with no explanation."
                    ),
                },
                {
                    "role": "user",
                    "content": f"Target language: {target_language}\n\nText:\n{input_text}",
                },
            ],
            temperature=0,
        )
        return (response.choices[0].message.content or "").strip()

    # Backward-compatible method name used by old Sarvam wrapper.
    def token_translate(self, input_text: str, target_language: str, model_name: str | None = None) -> str:
        return self.translate(input_text, target_language)

    # Backward-compatible no-op so existing startup code can still call load_model().
    def load_model(self, *args, **kwargs):
        return None
