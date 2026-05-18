from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[1] / "openai_service"))
from translator import OpenAITranslator


class SarvamAITranslator(OpenAITranslator):
    """Backward-compatible class name. Uses OpenAI, not Sarvam."""
    pass
