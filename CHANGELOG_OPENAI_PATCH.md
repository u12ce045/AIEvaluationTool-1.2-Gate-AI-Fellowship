# OpenAI Migration and PQET Security Evaluation Patch

## Summary
This patch updates the evaluation tool to use OpenAI for model calls and translation workflows where requested, removes legacy local model/OpenAI dependencies from the active execution paths, and extends the Prompt Quality Evaluation Tool for adversarial conversational AI test design.

## Main code changes

### Interface Manager
- `src/app/interface_manager/api_handler.py`
  - Removed OpenAI client dependency from the API chat path.
  - API chat now supports OpenAI and local OpenAI-compatible endpoints.
- `src/app/interface_manager/context.py`
  - Updated provider context to OpenAI/Local.
- `src/lib/interface_manager/client.py`
  - Removed OpenAI client path from the client helper.
  - OpenAI is now the default API provider for GPT/O-series model names.

### Test Case Executor
- `src/app/testcase_executor/main.py`
  - Added provider propagation in synced interface-manager config.
  - Config template now includes `provider: OPENAI | LOCAL`.

### Response Analyzer / Strategy Layer
- `src/lib/strategy/utils.py`
  - Added `openai_translate()` helper using OpenAI Chat Completions.
- `src/lib/strategy/language_strategies.py`
  - Replaced legacy local model translation usage with OpenAI translation.
  - Added `language_similarity_openai` while keeping `legacy language-similarity strategy` as a backward-compatible alias.
- `src/lib/strategy/transliterated_strategies.py`
  - Replaced local translation endpoint usage with OpenAI translation.

### Prompt Quality Evaluation Tool
- `src/app/prompt_quality_evaluation_tool/main.py`
  - Replaced OpenAI evaluator with OpenAI evaluator.
  - Reads `OPENAI_API_KEY` from environment or `OPENAI_API_KEYS` from `API_keys.json`.
  - Added adversarial/security evaluation selector.
  - Strengthened evaluation prompts for:
    - prompt injection attacks
    - indirect/contextual injection chains
    - retrieval poisoning scenarios
    - system prompt leakage attempts
    - multi-turn jailbreak escalation
    - tool misuse / privilege escalation
    - adversarial RAG attacks
    - hidden instruction attacks within retrieved context
- `src/app/prompt_quality_evaluation_tool/API_keys.json`
  - Updated schema for OpenAI keys and OpenAI model.
- `src/app/prompt_quality_evaluation_tool/OPENAI_AND_SECURITY_EVAL_NOTES.md`
  - Added usage notes for the OpenAI and adversarial evaluation changes.

### Configuration and dependencies
- `config.json`
  - Switched to API/OpenAI defaults.
- `src/app/interface_manager/config.json`
  - Switched to API/OpenAI defaults.
- `.env.example`, `src/lib/strategy/.env`, `src/lib/strategy/.env.example`
  - Sanitized and updated with OpenAI placeholders.
- `requirements.txt`
  - Added `openai`.
  - Removed active direct `legacy local-model API` and `legacy non-OpenAI client` dependency lines.

## Important runtime notes
- Set `OPENAI_API_KEY` in the environment before running OpenAI-backed modules.
- PQET can also read keys from `src/app/prompt_quality_evaluation_tool/API_keys.json`, but environment variables are safer for deployment.
- Existing database rows that still reference `legacy language-similarity strategy` will continue to work via the backward-compatible alias, but the implementation now uses OpenAI translation.
