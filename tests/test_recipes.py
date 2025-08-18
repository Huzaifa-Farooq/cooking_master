# --- TESTS ---
# tests/test_basic.py
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.db.session import get_db
from app.db.base_class import Base
from app.main import app
import os

# Use environment variable DATABASE_URL if present (set in GitHub Actions)
SQLALCHEMY_DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:postgres@localhost:5432/recipes_data"  # local dev
)

engine = create_engine(SQLALCHEMY_DATABASE_URL)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Override the get_db dependency to use test DB
def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)

# Optional: create tables for tests
@pytest.fixture(scope="module", autouse=True)
def create_test_db():
    Base.metadata.create_all(bind=engine)
    yield
    # Optional: drop tables after tests
    # Base.metadata.drop_all(bind=engine)

def test_list_recipes():
    """Check API endpoint returns list"""
    response = client.get("/api/v1/recipes/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_recipe_invalid():
    response = client.get("/api/v1/recipes/999999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Recipe not found"
