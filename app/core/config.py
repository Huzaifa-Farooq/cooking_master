from pydantic_settings import BaseSettings
import os


class Settings(BaseSettings):
    PROJECT_NAME: str
    DB_URL: str
    REDIS_URL: str
    CACHE_VERSION: str
    CACHE_ENABLED: bool

    @property
    def DATABASE_URL(self) -> str:
        return self.DB_URL

    class Config:
        env_file = os.path.join(os.path.dirname(__file__), "../../.env")
