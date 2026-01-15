import os
from typing import Optional
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # single DATABASE_URL preferred; fall back to local sqlite for dev
    database_url: str = os.getenv("DATABASE_URL", "sqlite:///./test.db")

    # optional separate Postgres pieces (kept for compatibility)
    postgres_user: Optional[str] = None
    postgres_password: Optional[str] = None
    postgres_db: Optional[str] = None

    class Config:
        # point to backend/.env regardless of current working directory
        env_file = os.path.abspath(os.path.join(os.path.dirname(__file__), ".env"))
        env_file_encoding = "utf-8"


settings = Settings()
