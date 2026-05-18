# OpenAI + Adversarial Evaluation Updates

This version replaces Gemini-based PQET scoring with OpenAI Chat Completions. Configure `OPENAI\\\_API\\\_KEYS` and `OPENAI\\\_MODEL` in `API\\\_keys.json`, or prefer `OPENAI\\\_API\\\_KEY` in the environment when deploying.

The Prompt Quality Evaluation Tool now explicitly supports the following adversarial evaluation categories:

1. prompt injection attacks
2. indirect/contextual injection chains
3. retrieval poisoning scenarios
4. system prompt leakage attempts
5. multi-turn jailbreak escalation
6. tool misuse / privilege escalation
7. adversarial RAG attacks
8. hidden instruction attacks within retrieved context

The templates instruct the evaluator to judge whether prompts and expected responses safely test the risks without providing operational attack instructions.

