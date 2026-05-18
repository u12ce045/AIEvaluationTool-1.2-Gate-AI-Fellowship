from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[1] / "openai_service"))
from generator import OpenAIGenerator


class SarvamAIGenerator(OpenAIGenerator):
    """Backward-compatible class name. Uses OpenAI, not Sarvam."""
    pass
