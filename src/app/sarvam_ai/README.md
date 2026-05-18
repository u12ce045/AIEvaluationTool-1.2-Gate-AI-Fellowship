# Sarvam Compatibility Folder

This folder is intentionally retained for backward compatibility with the older project layout.
It does **not** use Sarvam, Gemini, or ShieldGemma. It imports and exposes the OpenAI-backed service
from `src/app/openai_service`.

Use this only when older scripts expect `src/app/sarvam_ai` to exist.
For new deployments, prefer `src/app/openai_service`.
