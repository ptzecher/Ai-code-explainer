import httpx
import os
import traceback
from fastapi import FastAPI, Depends, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from dotenv import load_dotenv

from .models import ExplainRequest, ExplainResponse
from .services.explain import explain_code
from .providers.dummy_provider import DummyProvider
from .providers.openai_provider import OpenAIProvider

# Load environment variables from .env (override shell vars if needed)
load_dotenv(override=True)

app = FastAPI(title="AI Code Explainer", version="0.3.1")


def get_provider():
    use_dummy = os.getenv("USE_DUMMY_PROVIDER", "true").lower() == "true"
    if use_dummy:
        return DummyProvider()
    try:
        return OpenAIProvider()
    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=str(e))


# Serve static files (like index.html, CSS, JS)
app.mount("/static", StaticFiles(directory="app/static"), name="static")


@app.get("/", response_class=FileResponse)
async def root():
    """Serve the front-end UI."""
    return FileResponse("app/static/index.html")


@app.post("/explain", response_model=ExplainResponse)
async def explain(req: ExplainRequest, provider=Depends(get_provider)):
    """Explain code using the selected provider (dummy or OpenAI)."""
    try:
        return await explain_code(req, provider)
    except httpx.HTTPStatusError as e:
        status = e.response.status_code
        if status == 429:
            raise HTTPException(
                status_code=429,
                detail="OpenAI rate limit hit. Please wait a few seconds and try again.",
            )
        raise HTTPException(status_code=status, detail=str(e))
    except Exception as e:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail="Unexpected server error.")


@app.get("/health")
async def health():
    """Health check endpoint."""
    return {"status": "ok"}


@app.get("/debug/provider")
async def which_provider():
    """Debug endpoint to show which provider is active."""
    p = get_provider()
    return {
        "provider": p.__class__.__name__,
        "USE_DUMMY_PROVIDER": os.getenv("USE_DUMMY_PROVIDER"),
    }
