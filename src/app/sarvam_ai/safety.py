from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[1] / "openai_service"))
from safety import OpenAISafetyEvaluator


class ShieldGemmaSafety(OpenAISafetyEvaluator):
    """Backward-compatible class name. Uses OpenAI, not ShieldGemma/Gemini."""
    def __init__(self, metric="safety", *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.metric = metric

    def evaluate(self, prompt: str, response: str, metric: str = None):
        return super().evaluate(prompt=prompt, response=response, metric=metric or self.metric)
