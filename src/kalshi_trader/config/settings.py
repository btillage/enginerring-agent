"""Configuration management using pydantic-settings."""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # Kalshi API
    kalshi_api_key: str = ""
    kalshi_api_secret: str = ""
    kalshi_base_url: str = "https://api.elections.kalshi.com/trade-api/v2"

    # Trading limits
    max_position_size: int = 10_000  # dollars
    max_daily_loss: int = 1_000  # dollars
    cooldown_seconds: int = 60

    # Logging
    log_level: str = "INFO"
    log_format: str = "json"

    # Database
    database_url: str = "sqlite+aiosqlite:///kalshi.db"


settings = Settings()
