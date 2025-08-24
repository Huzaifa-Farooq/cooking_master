from pydantic_settings import BaseSettings
import os


class Settings(BaseSettings):
    PROJECT_NAME: str = "Cooking Master"
    DB_URL: str = "postgresql://postgres:postgres@localhost:5432/test_db"

    @property
    def DATABASE_URL(self) -> str:
        return self.DB_URL

    class Config:
        env_file = os.path.join(os.path.dirname(__file__), "../../.env")
