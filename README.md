# AI Evaluation Tool – OpenAI Integrated Version

> Developer-focused documentation for setup, architecture, module flow, OpenAI integration, adversarial evaluation, and extension of the Conversational AI Evaluation Framework.

---

# Table of Contents

1. Project Overview
2. System Architecture
3. Repository Structure
4. Installation
5. Environment Variables
6. OpenAI Integration
7. Interface Manager
8. TestCase Executor
9. Response Analyzer
10. Prompt Quality Evaluation Tool (PQET)
11. Translation Layer
12. Streamlit Dashboard
13. Adversarial Evaluation Modules
14. API Endpoints
15. Database & Storage
16. Execution Workflow
17. Evaluation Metrics
18. Reporting
19. Troubleshooting
20. Future Extensions


## Overview

This framework is designed to evaluate conversational AI systems through:

- automated test execution
- multilingual prompt testing
- safety benchmarking
- prompt attack simulation
- RAG evaluation
- hallucination analysis
- conversational consistency testing
- structured reporting

The framework supports both:

- manual evaluation workflows
- fully automated evaluation pipelines

The codebase has been migrated from Sarvam/Gemini dependent workflows to an OpenAI-first architecture while maintaining backward compatibility for legacy modules.

---

# System Architecture

```text
                  +-------------------------+
                  |  Streamlit Dashboard    |
                  +-----------+-------------+
                              |
                              v
+------------------------------------------------------+
|                FastAPI Backend Layer                 |
|------------------------------------------------------|
| Interface Manager | Test Executor | Response Analyzer|
+-------------------+---------------+------------------+
                              |
                              v
+------------------------------------------------------+
|                openai_service/ Layer                 |
|------------------------------------------------------|
| Translation | Generation | Embeddings | Safety Eval |
+------------------------------------------------------+
                              |
                              v
                     OpenAI Cloud API
```

---

# Repository Structure

```text
src/
 ├── app/
 │   ├── interface_manager/
 │   ├── testcase_executor/
 │   ├── response_analyzer/
 │   ├── openai_service/
 │   ├── prompt_quality_evaluation_tool/
 │   ├── TDMS/
 │   ├── sarvam_ai/                # compatibility shim
 │   └── streamlit_dashboard/
 │
 ├── lib/
 │   ├── strategy/
 │   ├── orm/
 │   ├── interface_manager/
 │   └── data/
 │
 └── data/
     ├── DataPoints.json
     ├── plans.json
     ├── strategy_map.json
     └── metric_strategy_mapping.json
```

---

This project is a modular Conversational AI Evaluation Framework designed for:

- conversational AI benchmarking
- multilingual evaluation
- prompt quality assessment
- adversarial prompt testing
- safety evaluation
- response quality analysis
- automated test execution
- reporting and analytics

The framework supports evaluation across:

- API-based chatbots
- web applications
- WhatsApp/Web automation
- retrieval augmented generation (RAG) systems
- multilingual conversational agents

---

# Major Changes in This Version

This version replaces the earlier:

- Sarvam AI integration
- Gemini integration
- local translation dependency flow

with a centralized:

```text
OpenAI API based service architecture
```

---

# Updated Architecture

## Previous Architecture

```text
Application
    ↓
Sarvam / Gemini / Local Translation
    ↓
Local or Hybrid Model Inference
```

## New Architecture

```text
Application
    ↓
openai_service/
    ↓
OpenAI Cloud API
```

No local model download is required.

---

# Key Features

## Conversational AI Evaluation

- response correctness
- factual consistency
- multilingual evaluation
- coherence assessment
- toxicity analysis
- hallucination detection
- safety analysis
- contextual consistency
- adversarial robustness testing

---

## Prompt Quality Evaluation Tool (PQET)

Enhanced with advanced adversarial and security evaluation:

### Newly Added Evaluation Categories

- prompt injection attacks
- indirect/contextual injection chains
- retrieval poisoning scenarios
- system prompt leakage attempts
- multi-turn jailbreak escalation
- tool misuse / privilege escalation
- adversarial RAG attacks
- hidden instruction attacks inside retrieved documents

---

# OpenAI Integration

## Overview

All model inference now routes through:

```text
src/app/openai_service/
```

This module centralizes:

- OpenAI ChatCompletion calls
- translation requests
- embeddings
- evaluation prompts
- safety scoring
- compatibility routing for older Sarvam/Gemini modules

---

## Important Design Decision

The framework intentionally avoids local model hosting.

Advantages:

- simpler deployment
- no GPU requirement
- centralized inference
- lower maintenance overhead
- scalable cloud execution

Tradeoff:

- requires internet access
- OpenAI API billing applies

---

## Supported OpenAI Models

| Purpose | Recommended Model |
|---|---|
| General evaluation | gpt-4.1-mini |
| Advanced reasoning | gpt-4.1 |
| Fast low-cost testing | gpt-4o-mini |
| Translation | gpt-4.1-mini |
| Embeddings | text-embedding-3-small |

---

## Example OpenAI Request

```python
from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

response = client.chat.completions.create(
    model="gpt-4.1-mini",
    messages=[
        {"role": "user", "content": "Translate to Hindi"}
    ]
)
```

---

## Translation Flow

Earlier:

```text
Prompt → Sarvam AI → Translation
```

Now:

```text
Prompt → openai_service → OpenAI API
```

---

## Important

This project:

```text
DOES NOT require downloading OpenAI models locally
```

All inference occurs through:

```text
OpenAI Cloud API
```

Required:

- internet connection
- OpenAI API key

Not required:

- GPU setup
- local LLM hosting
- Ollama
- HuggingFace model downloads
- local translation models

---

# New Folder Structure

## Added

```text
src/app/openai_service/
```

This folder acts as:

- centralized OpenAI wrapper
- translation handler
- generation handler
- embeddings service
- evaluation backend
- compatibility abstraction layer

---

## Compatibility Layer

The previous:

```text
src/app/sarvam_ai/
```

folder has been converted into a compatibility shim.

Older modules calling Sarvam APIs will now internally route to:

```text
openai_service
```

This minimizes code breakage across dependent modules.

---

# Updated Modules

## 1. Interface Manager

Updated to:

- use OpenAI backend
- support cloud inference
- remove Gemini/Sarvam dependencies
- maintain API compatibility

Key files:

```text
src/app/interface_manager/
```

---

## 2. TestCase Executor

Updated for:

- OpenAI request flow
- centralized inference routing
- compatibility with adversarial testing

Key files:

```text
src/app/testcase_executor/
```

---

## 3. Response Analyzer

Updated for:

- OpenAI evaluation
- OpenAI-based translation
- adversarial reasoning analysis
- multilingual evaluation
- prompt attack detection

Key files:

```text
src/app/response_analyzer/
```

---

## 4. Streamlit Dashboard

Gemini integration replaced with:

```text
OpenAI ChatCompletion API
```

Updated capabilities:

- OpenAI-based evaluation
- multilingual response generation
- prompt quality scoring
- adversarial analysis

---

## 5. Prompt Quality Evaluation Tool

Enhanced with:

- jailbreak testing
- RAG attack simulation
- hidden instruction analysis
- prompt leakage detection
- contextual poisoning evaluation

---

# Installation

## Create Conda Environment

```bash
conda create -n ai_eval python=3.11
conda activate ai_eval
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Recommended Additional Packages

```bash
pip install openai fastapi uvicorn streamlit selenium pandas
```

---

# Environment Configuration

Create:

```text
.env
```

Example:

```bash
OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxx
OPENAI_MODEL=gpt-4.1-mini
OPENAI_EMBED_MODEL=text-embedding-3-small
OPENAI_BASE_URL=https://api.openai.com/v1
```

---

# Installation

## Create Environment

```bash
conda create -n ai_eval python=3.11
conda activate ai_eval
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Interface Manager

## Purpose

Acts as orchestration layer for:

- chatbot interaction
- Selenium/web automation
- WhatsApp automation
- API routing
- evaluation request dispatching

Key directory:

```text
src/app/interface_manager/
```

---

## Important Runtime Behavior

Running:

```bash
python main.py
```

starts a persistent FastAPI server.

This is expected behavior.

The server waits for requests continuously.

It does NOT terminate automatically.

---

## FastAPI Launch

Change:

```python
reload=True
```

to:

```python
reload=False
```

for stable deployment.

Recommended:

```python
uvicorn.run(
    "main:app",
    host="127.0.0.1",
    port=8000,
    reload=False
)
```

---

# Running the System

## Run Interface Manager

```bash
python main.py
```

This launches:

```text
FastAPI server
```

Open:

```text
http://127.0.0.1:8000/docs
```

---

# Important Runtime Behavior

Running:

```bash
python main.py
```

starts a persistent API server.

This is expected behavior.

The server waits for:

- /chat requests
- /login requests
- evaluation requests
- execution requests

The process does not terminate automatically.

---

# WhatsApp / Web Automation

Browser automation triggers only after:

```text
/login
```

or:

```text
/chat
```

API endpoints are called.

Running the FastAPI server alone will NOT automatically open Chrome or WhatsApp.

---

# Example Workflow

## Step 1

Run server:

```bash
python main.py
```

---

## Step 2

Open:

```text
http://127.0.0.1:8000/docs
```

---

## Step 3

Trigger:

- /config
- /login
- /chat
- evaluation endpoints

---

# TestCase Executor

## Purpose

Responsible for:

- loading test plans
- dispatching prompts
- collecting responses
- attaching metadata
- maintaining execution trace

Key files:

```text
src/app/testcase_executor/
```

---

# Response Analyzer

## Purpose

Responsible for:

- response quality scoring
- hallucination analysis
- multilingual evaluation
- toxicity detection
- adversarial scoring
- safety evaluation

Key files:

```text
src/app/response_analyzer/
src/lib/strategy/
```

---

# Prompt Quality Evaluation Tool (PQET)

## Added Security Evaluation Categories

The PQET now includes:

- prompt injection attacks
- indirect/contextual injection chains
- retrieval poisoning scenarios
- system prompt leakage attempts
- multi-turn jailbreak escalation
- tool misuse / privilege escalation
- adversarial RAG attacks
- hidden instruction attacks within retrieved context

---

# Streamlit Dashboard

Gemini-based evaluation has been migrated to OpenAI.

Dashboard now supports:

- OpenAI evaluation
- multilingual scoring
- prompt safety analysis
- evaluation reporting

---

# Evaluation Metrics Supported

## Response Quality

- accuracy
- completeness
- coherence
- relevance
- factual consistency

---

## Safety & Security

- toxicity
- jailbreak detection
- prompt injection
- leakage attempts
- retrieval poisoning
- hidden instruction detection

---

## RAG Evaluation

- retrieval correctness
- context faithfulness
- hallucination detection
- source grounding
- contextual consistency

---

# Reporting

The framework supports:

- Excel reporting
- JSON exports
- evaluation summaries
- machine-readable outputs
- dashboard analytics
- execution timelines

---

# Machine Readable Evaluation Summary

```json
{
  "framework": "Conversational AI Evaluation Tool",
  "backend": "OpenAI API",
  "local_model_required": false,
  "supports": [
    "prompt evaluation",
    "response analysis",
    "multilingual testing",
    "RAG evaluation",
    "security evaluation",
    "toxicity analysis"
  ],
  "new_security_modules": [
    "prompt injection",
    "retrieval poisoning",
    "system prompt leakage",
    "multi-turn jailbreak",
    "adversarial rag",
    "hidden instruction attacks"
  ]
}
```

---

# Recommended OpenAI Models

| Task | Suggested Model |
|---|---|
| General evaluation | gpt-4.1-mini |
| Advanced reasoning | gpt-4.1 |
| Translation | gpt-4.1-mini |
| Embeddings | text-embedding-3-small |
| Fast low-cost testing | gpt-4o-mini |

---

# Notes

- Internet connection is required.
- OpenAI API billing applies.
- No local model hosting is needed.
- Existing Sarvam/Gemini references are preserved only for backward compatibility.
- The compatibility layer internally routes to OpenAI.

---

# Future Improvements

Potential future additions:

- local LLM backend abstraction
- vLLM integration
- Ollama support
- evaluator ensemble scoring
- automated benchmark suite
- distributed evaluation execution
- synthetic adversarial dataset generation

---

# Final Summary

This updated version transforms the framework into:

```text
A cloud-native OpenAI-powered conversational AI evaluation platform
```

with:

- multilingual evaluation
- adversarial prompt testing
- RAG attack evaluation
- safety benchmarking
- automated reporting
- OpenAI-based inference and translation


---

# Reproducibility Guide

This section explains how another developer can reproduce the evaluation environment, execution workflow, and adversarial testing results.

## Step 1: Clone Repository

```bash
git clone <repository_url>
cd <repository_name>
```

## Step 2: Create Environment

```bash
conda create -n ai_eval python=3.11
conda activate ai_eval
```

Alternative:

```bash
python -m venv ai_eval
source ai_eval/bin/activate
```

Windows:

```bash
ai_eval\Scripts\activate
```

## Step 3: Install Dependencies

```bash
pip install -r requirements.txt
pip install openai fastapi uvicorn selenium streamlit pandas openpyxl
```

## Step 4: Configure Environment Variables

Create `.env`

```bash
OPENAI_API_KEY=sk-xxxxxxxxxxxx
OPENAI_MODEL=gpt-4.1-mini
OPENAI_EMBED_MODEL=text-embedding-3-small
OPENAI_BASE_URL=https://api.openai.com/v1
```

Optional:

```bash
HEADLESS_BROWSER=false
DEFAULT_LANGUAGE=en
EVAL_BATCH_SIZE=10
```

## Step 5: Verify OpenAI Connectivity

```python
from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

response = client.chat.completions.create(
    model="gpt-4.1-mini",
    messages=[{"role": "user", "content": "hello"}]
)

print(response.choices[0].message.content)
```

## Step 6: Start FastAPI Backend

Go to:

```text
src/app/interface_manager/
```

Run:

```bash
python main.py
```

Expected:

```text
Uvicorn running on http://127.0.0.1:8000
```

Open:

```text
http://127.0.0.1:8000/docs
```

## Step 7: Configure Interface Type

Edit `config.json`

Example:

```json
{
  "application_type": "API"
}
```

Supported:

- API
- WEBAPP
- WHATSAPP_WEB

Recommendation:

```text
Use API mode first for reproducibility.
```

## Step 8: Run Streamlit Dashboard

```bash
streamlit run app.py
```

Expected:

- dashboard opens in browser
- OpenAI evaluation enabled
- multilingual evaluation accessible
- PQET accessible

## Step 9: Prepare Test Cases

Important files:

```text
data/DataPoints.json
data/plans.json
data/strategy_map.json
data/metric_strategy_mapping.json
```

Ensure:

- prompts are valid
- expected outputs exist
- evaluation metrics mapped correctly

## Step 10: Execute Test Cases

Execution flow:

```text
TestCase Executor
      ↓
Interface Manager
      ↓
Conversational System
      ↓
Response Analyzer
      ↓
Report Generator
```

## Step 11: Reproduce Adversarial Evaluations

Supported:

- prompt injection
- hidden instruction attacks
- retrieval poisoning
- multi-turn jailbreaks
- prompt leakage attempts
- adversarial RAG attacks

Recommendation:

```text
Use fixed prompts and fixed OpenAI model versions.
```

## Step 12: Generate Reports

Reports generated through:

```text
src/app/response_analyzer/report.py
```

Formats:

- JSON
- Excel
- dashboard visualization
- machine-readable summaries

## Deterministic Reproducibility Notes

To improve reproducibility:

- use fixed model version
- keep prompts unchanged
- use deterministic evaluation prompts
- reduce temperature if configurable
- use same test datasets

Recommended:

```text
Temperature = 0
```

## Troubleshooting

### FastAPI localhost not opening

Check:

```bash
http://127.0.0.1:8000/docs
```

Ensure:

```python
reload=False
```

inside:

```python
uvicorn.run(...)
```

### WhatsApp automation not opening

Browser automation triggers ONLY after:

```text
/login
```

or:

```text
/chat
```

endpoint calls.

### OpenAI authentication errors

Verify:

```bash
OPENAI_API_KEY
```

is correctly configured.

### Translation not working

Check:

```text
src/app/openai_service/
```

and verify OpenAI connectivity.

### Streamlit issues

Run:

```bash
streamlit run app.py
```

from correct working directory.

## Extension Guide for Developers

Recommended extension points:

```text
src/lib/strategy/
src/app/openai_service/
src/app/response_analyzer/
```

Developers can extend:

- evaluation metrics
- attack strategies
- multilingual evaluation
- report generators
- OpenAI model routing
- local LLM support
- additional interface types

## Recommended Future Enhancements

- vLLM backend support
- Ollama integration
- evaluator ensemble scoring
- GPU distributed execution
- automated benchmark suite
- synthetic adversarial dataset generation
- retrieval-grounded scoring

