"""
Application configuration using Pydantic Settings
"""

from functools import lru_cache
from typing import List

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Application settings
    """

    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8", case_sensitive=False, extra="ignore"
    )

    # App settings
    app_name: str = Field(default="Transparency Agent", alias="APP_NAME")
    debug: bool = Field(default=False, alias="DEBUG")

    # Server settings
    host: str = Field(default="0.0.0.0", alias="HOST")
    port: int = Field(default=8000, alias="PORT")

    # CORS settings
    allowed_origins: List[str] = Field(
        default=["http://localhost:3000", "http://localhost:8080"],
        alias="ALLOWED_ORIGINS",
    )

    # External APIs
    external_api_base_url: str = Field(
        default="https://api.example.com", alias="EXTERNAL_API_BASE_URL"
    )
    external_api_key: str = Field(default="", alias="EXTERNAL_API_KEY")

    # Database (if needed)
    database_url: str = Field(
        default="sqlite:///./transparency_agent.db", alias="DATABASE_URL"
    )

    # Logging
    log_level: str = Field(default="INFO", alias="LOG_LEVEL")


@lru_cache()
def get_settings() -> Settings:
    """
    Get cached settings instance
    """
    return Settings()
