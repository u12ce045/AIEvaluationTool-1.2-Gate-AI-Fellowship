"""
Backward-compatible Sarvam AI service path.

This module keeps the old folder/endpoint shape but routes all tasks to OpenAI.
No Sarvam/Gemini/ShieldGemma model is downloaded or loaded locally.
"""
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[1] / "openai_service"))
from main import app  # re-export the OpenAI FastAPI app

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=16000)
