from fastapi import FastAPI
from app.api.v1 import recipe

app = FastAPI(
    title="Global Recipe Explorer",
    debug=True,
    )

# include routes from recipe.py
app.include_router(recipe.router, prefix="/api/v1/recipes", tags=["recipes"])
