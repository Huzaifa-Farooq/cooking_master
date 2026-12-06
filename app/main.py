from fastapi import FastAPI
from app.api.v1 import recipe
from fastapi.middleware.cors import CORSMiddleware

from app.core.cache import ping, cache_stats

app = FastAPI(
    title="Global Recipe Explorer",
    debug=True,
    )

origins = [
    "http://localhost:3000",
    "http://localhost:3001",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["GET"],    # allow GET only.
    allow_headers=["*"],    # allow all headers
)
# include routes from recipe.py
app.include_router(recipe.router, prefix="/api/v1/recipes", tags=["recipes"])


@app.get("/health", tags=["ops"])
def health():
    return {"status": "ok"}


@app.get("/health/cache", tags=["ops"])
def health_cache():
    """Cache status and hit rate. Redis being down is reported, not fatal."""
    return {"redis_reachable": ping(), **cache_stats()}
