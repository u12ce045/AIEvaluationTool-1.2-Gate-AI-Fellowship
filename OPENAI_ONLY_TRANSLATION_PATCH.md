# OpenAI-only translation patch

This patch removes the legacy local/legacy local model translation service folder and routes translation-related strategies through OpenAI.

## Key changes
- Removed `removed legacy local model app` from the packaged project.
- `language_similarity_openai` is the active translation similarity strategy.
- Legacy `language_similarity_gt` now delegates to OpenAI translation for compatibility where still referenced by older data.
- Removed `legacy language-similarity strategy` references from active code and data.
- Removed legacy non-OpenAI dependency references from `requirements.txt`.
- Updated README/config notes to use `OPENAI_API_KEY` and `OPENAI_TRANSLATION_MODEL`.

## Required environment variables
```bash
export OPENAI_API_KEY="your_openai_key"
export OPENAI_TRANSLATION_MODEL="gpt-4.1-mini"
```

## Important
If your existing database already contains rows named `legacy language-similarity strategy`, update them to `language_similarity_openai`, or re-import the patched strategy JSON files.
