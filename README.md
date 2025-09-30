FastAPI service that explains code snippets using LLMs. Supports a dummy provider for testing and OpenAI for real explanations. Includes a minimal HTML UI.

## Features
- FastAPI + Pydantic backend
- Provider abstraction (Dummy / OpenAI)
- Prompt templates with structured JSON output
- Simple front-end (`/`)

## Run (conda)
```bash
conda create -n ai-code-explainer python=3.11 -y
conda activate ai-code-explainer
pip install -r requirements.txt
uvicorn app.main:app --reload