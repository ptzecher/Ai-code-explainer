from .base import LLMProvider

class DummyProvider(LLMProvider):
    async def complete_json(self, system: str, prompt: str):
        # Deterministic fake response
        return {
            "summary": "Explains the code at a high level.",
            "steps": ["Read inputs", "Perform operation", "Return result"],
            "key_concepts": ["syntax", "control flow"],
            "potential_issues": ["Lack of input validation"],
            "estimated_complexity": "simple"
        }