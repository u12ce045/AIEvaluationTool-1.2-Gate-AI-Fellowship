# @author Sudarsun S
# @date 24/10/2025
# Library utility to detect and translate text using OpenAI for translation.

from typing import Optional
import asyncio
import os
from openai import OpenAI
from iso639 import Language

def lang_translate(text: str, target_language: str = "en") -> str:
    """Translate text with OpenAI or the local OpenAI compatibility service."""
    if not text:
        return text

    service_url = os.getenv("OPENAI_SERVICE_URL", "").rstrip("/")
    if service_url:
        import requests
        try:
            response = requests.post(
                f"{service_url}/translate",
                json={"input_text": text, "target_language": target_language},
                timeout=120,
            )
            response.raise_for_status()
            return (response.json().get("translated") or text).strip()
        except Exception:
            pass

    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    response = client.chat.completions.create(
        model=os.getenv("OPENAI_TRANSLATION_MODEL", os.getenv("OPENAI_MODEL", "gpt-4.1-mini")),
        messages=[
            {"role": "system", "content": "You are a translation engine. Return only the translated text."},
            {"role": "user", "content": f"Translate this text to {target_language}:\n\n{text}"},
        ],
        temperature=0,
    )
    return (response.choices[0].message.content or "").strip()

def lang_detect(text: str) -> str:
    from langdetect import detect
    try:
        return detect(text)
    except Exception:
        return "unknown"

def iso639_to_language_name(lang_code: str) -> Optional[str]:
    """
    Convert ISO 639 language code to language name.
    :param lang_code: ISO 639 language code.
    :return: Language name.
    """
    if len(lang_code) == 2:
        return Language.from_part1(lang_code).name.lower()
    elif len(lang_code) == 3:
        return Language.from_part3(lang_code).name.lower()
    
    raise ValueError(f"Invalid ISO 639 language code: {lang_code}")

def language_name_to_iso639(lang_name: str, need_part3=False) -> Optional[str]:
    """
    Convert language name to ISO 639 language code.
    :param lang_name: Language name.
    :return: ISO 639 language code (2 or 3 letters code).
    """
    lang_name = lang_name.title() # Capitalize first letter to match Language enum
    lang = Language.from_name(lang_name)
    return lang.part3 if need_part3 else lang.part1

# Test
# result = asyncio.run(lang_translate("Bonjour tout le monde", target_language="en"))
# print("Translated Text:", result)
# detected_lang = asyncio.run(lang_detect("Bonjour tout le monde"))
# print("Detected Language:", detected_lang)