from pathlib import Path
from typing import Literal 
from pydantic import (
    field_validator,
)
from pydantic_settings import BaseSettings, SettingsConfigDict

PROJECT_ROOT = Path(__file__).resolve().parents[1]

class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=PROJECT_ROOT / ".env",
        env_ignore_empty=True,
        extra="ignore",
    )

    API_V1_STR: str = "/api/v1"
    # 60 minutes * 24 hours * 8 = 8 days
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60
    # FRONTEND_HOST: str = "http://localhost:5173"
    FASTAPI_ENV: Literal["development", "production"] = "development"

    PROJECT_NAME: str = "Reading List"
    DATABASE_URL: str
    SECRET_KEY: str

    @field_validator("DATABASE_URL")
    @classmethod
    def must_be_sql_server(cls, value: str) -> str:
        if not value.startswith("mssql+pyodbc://"):
            raise ValueError("DATABASE_URL must start with mssql+pyodbc://")
        return value


settings = Settings()
