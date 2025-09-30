# app/models.py
from typing import List, Optional
from pydantic import BaseModel, Field

class ExplainRequest(BaseModel):
    code: str = Field(..., description="Source code to explain")
    language: Optional[str] = Field(default=None, description="e.g., python, javascript")
    detail: str = Field(default="balanced", description="brief|balanced|deep")
    style: str = Field(default="plain-english", description="plain-english|step-by-step|beginner")

class Explanation(BaseModel):
    summary: str
    steps: List[str]
    key_concepts: List[str]
    potential_issues: List[str]
    estimated_complexity: str

class ExplainResponse(BaseModel):
    language_detected: str
    explanation: Explanation