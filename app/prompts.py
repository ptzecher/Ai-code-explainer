# app/prompts.py
EXPLAIN_SYSTEM = """You are a precise senior engineer.
Explain code clearly. If unsure, say so. Avoid hallucinations."""

EXPLAIN_TEMPLATE = """Explain the following {language_hint} code.
Audience style: {style}. Detail level: {detail}.

Return JSON with keys:
- summary (string)
- steps (array of strings)
- key_concepts (array of strings)
- potential_issues (array of strings)
- estimated_complexity (trivial|simple|moderate|advanced)

CODE:
---
{code}
---"""
