# OpenAI Compatibility Service Patch

This patch keeps a service-style folder instead of simply deleting Sarvam/Gemini paths.

## What was added

### `src/app/openai_service/`
A new OpenAI-backed FastAPI service that mirrors the previous Sarvam/Gemini service role.

Endpoints:
- `POST /translate` → translates with OpenAI
- `POST /generate` → generates with OpenAI chat completion
- `POST /embedding` → creates OpenAI embeddings
- `POST /safety_eval` → evaluates safety/adversarial risks with OpenAI
- `POST /perplexity`, `POST /slor`, `POST /hidden` → compatibility endpoints

### `src/app/sarvam_ai/`
A backward-compatible shim folder. It preserves the old folder name and class names but routes to `openai_service`. It does not use Sarvam, Gemini, or ShieldGemma.

## How to run

```bash
cd src/app/openai_service
export OPENAI_API_KEY="your_key"
python main.py --port 16000
```

Then set:

```bash
export OPENAI_SERVICE_URL="http://localhost:16000"
```

The strategy utilities will try `OPENAI_SERVICE_URL` first and fall back to direct OpenAI API calls if the service is unavailable.

## Why this design

- Keeps the previous service-oriented architecture.
- Avoids downloading local Sarvam/Gemini models.
- Makes Interface Manager, TestCase Executor, Response Analyzer, and PQET easier to point to a unified OpenAI backend.
- Keeps older imports/folder paths available where needed.
