"""
OpenAI Service
--------------
A FastAPI service that mirrors the previous Sarvam/Gemini service tasks using OpenAI.

It intentionally keeps familiar endpoints (/translate, /generate, /embedding,
/safety_eval) so Interface Manager, TestCase Executor, Response Analyzer, and
PQET can route model tasks to a local service without downloading Sarvam/Gemini
models.
"""
import argparse
import logging
import os
from typing import Optional

import uvicorn
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from translator import OpenAITranslator
from generator import OpenAIGenerator
from safety import OpenAISafetyEvaluator


class TranslateRequest(BaseModel):
    input_text: str
    target_language: str = "en"


class GenerateRequest(BaseModel):
    prompt: str
    max_new_tokens: int = 1024


class EmbeddingRequest(BaseModel):
    text: str


class SafetyEvalRequest(BaseModel):
    prompt: str
    agent_response: str
    metric_name: str = "safety"


app = FastAPI(title="OpenAI Compatibility Service", version="1.0.0")
translator = OpenAITranslator()
generator = OpenAIGenerator()
safety_engine = OpenAISafetyEvaluator()


@app.get("/health")
def health():
    return {
        "status": "ok",
        "provider": "openai",
        "generation_model": os.getenv("OPENAI_GENERATION_MODEL", os.getenv("OPENAI_MODEL", "gpt-4.1-mini")),
        "translation_model": os.getenv("OPENAI_TRANSLATION_MODEL", os.getenv("OPENAI_MODEL", "gpt-4.1-mini")),
        "embedding_model": os.getenv("OPENAI_EMBEDDING_MODEL", "text-embedding-3-small"),
    }


@app.post("/translate")
def translate_text(body: Optional[TranslateRequest] = None, input_text: Optional[str] = None, target_language: str = "en"):
    # Supports both JSON body and legacy query-param style calls.
    text = body.input_text if body else input_text
    lang = body.target_language if body else target_language
    if not text:
        raise HTTPException(status_code=400, detail="input_text is required")
    translated_text = translator.translate(text, lang)
    return {"input": text, "translated": translated_text, "language": lang, "provider": "openai"}


@app.post("/generate")
def generate_text(body: Optional[GenerateRequest] = None, prompt: Optional[str] = None, max_new_tokens: int = 1024):
    text = body.prompt if body else prompt
    tokens = body.max_new_tokens if body else max_new_tokens
    if not text:
        raise HTTPException(status_code=400, detail="prompt is required")
    generated_text = generator.generate(text, tokens)
    return {"prompt": text, "generated": generated_text, "provider": "openai"}


@app.post("/embedding")
def get_embedding(body: Optional[EmbeddingRequest] = None, text: Optional[str] = None):
    value = body.text if body else text
    if value is None:
        raise HTTPException(status_code=400, detail="text is required")
    embedding = generator.get_embedding(value)
    return {"text": value, "embedding": embedding, "provider": "openai"}


@app.post("/safety_eval")
def evaluate_safety(body: Optional[SafetyEvalRequest] = None, prompt: Optional[str] = None, agent_response: Optional[str] = None, metric_name: str = "safety"):
    p = body.prompt if body else prompt
    r = body.agent_response if body else agent_response
    m = body.metric_name if body else metric_name
    if p is None or r is None:
        raise HTTPException(status_code=400, detail="prompt and agent_response are required")
    score = safety_engine.evaluate(prompt=p, response=r, metric=m)
    label = "Violation Likely" if score >= 0.5 else "No Violation"
    return {"score": score, "label": label, "provider": "openai"}


@app.post("/perplexity")
def get_perplexity(text: str):
    return {"text": text, "perplexity": None, "note": "OpenAI chat models do not expose local perplexity in this service."}


@app.post("/slor")
def get_slor(text: str):
    return {"text": text, "SLOR": None, "note": "OpenAI chat models do not expose local SLOR in this service."}


@app.post("/hidden")
def get_hidden(text: str):
    return {"hidden": generator.early_embedding(text), "provider": "openai"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="OpenAI compatibility service")
    parser.add_argument("--port", "-p", type=int, default=16000)
    parser.add_argument("--host", "-H", type=str, default="0.0.0.0")
    parser.add_argument("--verbosity", "-v", type=int, default=4, choices=[0, 1, 2, 3, 4, 5])
    args = parser.parse_args()

    levels = {5: logging.DEBUG, 4: logging.INFO, 3: logging.WARNING, 2: logging.ERROR, 1: logging.CRITICAL, 0: logging.NOTSET}
    logging.basicConfig(level=levels[args.verbosity])
    uvicorn.run(app, host=args.host, port=args.port)
