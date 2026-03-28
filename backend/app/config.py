from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    app_name: str = "HealthCalc API"
    app_version: str = "1.0.0"
    database_url: str = "postgresql+asyncpg://postgres:postgres@localhost:5432/healthcalc"
    log_requests: bool = True
    cors_origins: list[str] = ["http://localhost:8501", "http://localhost:3000"]

    class Config:
        env_file = ".env"


@lru_cache()
def get_settings() -> Settings:
    return Settings()
