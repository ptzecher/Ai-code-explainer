from ..models import ExplainRequest, ExplainResponse, Explanation
from .. import prompts

def guess_language(code: str, explicit: str | None) -> str:
    if explicit:
        return explicit.lower()
    if "def " in code and "import " in code:
        return "python"
    if "console.log" in code or "function " in code:
        return "javascript"
    if "#include" in code:
        return "c/cpp"
    return "unknown"

async def build_prompt(req: ExplainRequest):
    lang = guess_language(req.code, req.language)
    user_prompt = prompts.EXPLAIN_TEMPLATE.format(
        language_hint=lang if lang != "unknown" else "unknown-language",
        style=req.style,
        detail=req.detail,
        code=req.code
    )
    return prompts.EXPLAIN_SYSTEM, user_prompt, lang

async def explain_code(req: ExplainRequest, provider) -> ExplainResponse:
    system, prompt, detected = await build_prompt(req)
    data = await provider.complete_json(system, prompt)
    explanation = Explanation(
        summary=data.get("summary", ""),
        steps=data.get("steps", []),
        key_concepts=data.get("key_concepts", []),
        potential_issues=data.get("potential_issues", []),
        estimated_complexity=data.get("estimated_complexity", "moderate"),
    )
    return ExplainResponse(language_detected=detected, explanation=explanation)