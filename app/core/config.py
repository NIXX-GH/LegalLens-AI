"""Application configuration.

Settings are loaded from environment variables (and a local `.env` file in
development) and validated by Pydantic. Importing `settings` anywhere in the
app gives you a single, type-checked source of configuration truth.
"""

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # Each attribute maps to an environment variable of the same (upper-cased)
    # name. Pydantic validates the type and raises a clear error if missing.
    app_env: str = "development"
    app_name: str = "Financial Document Analyzer"

    
    database_url: str = "postgresql://findoc:findoc@localhost:5432/findoc"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,  # APP_NAME and app_name both map here
        extra="ignore",  # ignore unrelated env vars instead of erroring
    )


@lru_cache
def get_settings() -> Settings:
    """Return a cached Settings instance.

    `lru_cache` means the `.env` file and environment are read exactly once,
    not on every import. This is the standard FastAPI dependency pattern.
    """
    return Settings()


# Convenience singleton for simple imports: `from app.core.config import settings`
settings = get_settings()
