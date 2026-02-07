import os
from fastapi import FastAPI, Header, HTTPException, Query
import httpx

API_KEY = os.environ.get("CLAWSEARCH_API_KEY", "")
SEARXNG_BASE_URL = os.environ.get("SEARXNG_BASE_URL", "http://searxng:8080").rstrip("/")

app = FastAPI(title="ClawSearch API", version="1.0.0")


def require_key(x_api_key: str | None):
    if not API_KEY:
        raise HTTPException(status_code=500, detail="server_not_configured")
    if not x_api_key or x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="unauthorized")


@app.get("/health")
async def health():
    return {"ok": True}


@app.get("/v1/search")
async def search(
    query: str = Query(..., min_length=1),
    x_api_key: str | None = Header(default=None, alias="X-API-Key"),
):
    require_key(x_api_key)

    params = {
        "q": query,
        "format": "json",
    }

    url = f"{SEARXNG_BASE_URL}/search"
    timeout = httpx.Timeout(20.0)

    async with httpx.AsyncClient(timeout=timeout) as client:
        r = await client.get(url, params=params)
        # If searxng is unhappy, surface it.
        if r.status_code != 200:
            raise HTTPException(status_code=502, detail={"upstream_status": r.status_code, "body": r.text[:500]})
        return r.json()
