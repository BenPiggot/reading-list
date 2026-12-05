import warnings
from typing import Any, Literal 
from pydantic import (
    EmailStr,
    HttpUrl,
    field_validator,

)
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file="../.env",
        env_ignore_empty=True,
        extra="ignore",
    )

    API_V1_STR: str = "/api/v1"
    SECRET_KEY: str
    # 60 minutes * 24 hours * 8 = 8 days
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 8
    FRONTEND_HOST: str = "http://localhost:5173"
    FASTAPI_ENV: Literal["development", "production"] = "development"

    PROJECT_NAME: str = "Reading List"
    DATABASE_URL: str #TODO: Replace with actual database URL from environment variables

    @field_validator("DATABASE_URL", mode="before")
    @classmethod
    def _use_sql_server(cls, value: Any) -> str:
        database_url = str(value)
        # if not value:
        #     raise ValueError("DATABASE_URL must be set")
        # return str(value)

warnings.filterwarnings("ignore", category=DeprecationWarning)