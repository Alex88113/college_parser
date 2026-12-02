from functools import lru_cache

from pydantic import Field, HttpUrl
from pydantic_settings import BaseSettings, SettingsConfigDict


class UserSettings(BaseSettings):
    JOURNAL_NAME: str = Field(min_length=5)
    JOURNAL_PASSWORD: str = Field(min_length=5)
    APP_KEY: str = Field(min_length=5)
    AUTH_URL: HttpUrl
    BASE_URL: HttpUrl

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore",  # игнорировать лишние переменные в .env
        case_sensitive=True,
    )

@lru_cache(maxsize=1)
def get_user_settings() -> UserSettings:
    return UserSettings() # type: ignore[call-arg]


def get_user_config() -> dict[str, str]:
    settings = get_user_settings()
    return {
        "username": settings.JOURNAL_NAME,
        "password": settings.JOURNAL_PASSWORD,
        "application_key": settings.APP_KEY,
    }


