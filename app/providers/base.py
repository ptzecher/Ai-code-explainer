from abc import ABC, abstractmethod
from typing import Dict

class LLMProvider(ABC):
    @abstractmethod
    async def complete_json(self, system: str, prompt: str) -> Dict:
        """Return a parsed JSON dict from the model response."""
        ...