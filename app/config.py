from functools import lru_cache
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # override these in .env
    DATABASE_URL: str = "postgresql+psycopg2://postgres:postgres@localhost:5432/clericore"
    BACKEND_CORS_ORIGINS: list[str] = ["http://localhost:3000", "http://127.0.0.1:3000"]

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

@lru_cache
def get_settings() -> Settings:
    return Settings()