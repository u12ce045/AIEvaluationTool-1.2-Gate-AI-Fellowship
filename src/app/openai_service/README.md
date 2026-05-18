# OpenAI Compatibility Service

This folder replaces the earlier Sarvam/Gemini model-serving role with OpenAI-backed endpoints.
It avoids downloading local Sarvam/Gemini models and lets the rest of the evaluation platform send
requests to a local FastAPI service.

## Run

```bash
cd src/app/openai_service
export OPENAI_API_KEY="your_key"
python main.py --port 16000
```

## Endpoints

- `POST /translate` → OpenAI translation
- `POST /generate` → OpenAI chat generation
- `POST /embedding` → OpenAI embeddings
- `POST /safety_eval` → OpenAI safety/adversarial evaluation
- `POST /perplexity`, `POST /slor` → compatibility endpoints returning `None`

JSON example:

```bash
curl -X POST http://localhost:16000/translate \
  -H "Content-Type: application/json" \
  -d '{"input_text":"नमस्ते", "target_language":"en"}'
```
