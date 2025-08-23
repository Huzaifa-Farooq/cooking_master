from fastapi import FastAPI
from app.api.v1 import recipe
from fastapi.middleware.cors import CORSMiddleware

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
    allow_methods=["*"],    # allow GET, POST, PUT, DELETE, etc.
    allow_headers=["*"],    # allow all headers
)
# include routes from recipe.py
app.include_router(recipe.router, prefix="/api/v1/recipes", tags=["recipes"])
