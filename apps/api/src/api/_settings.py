from typing import Final, Literal

from config import AdventSettings
from pydantic import HttpUrl, SecretStr
from pydantic_settings import SettingsConfigDict


class APISettings(AdventSettings):
    """API-specific settings."""

    ALLOWED_ORIGINS: list[HttpUrl | Literal["*"]]

    CLERK_JWKS_URL: HttpUrl
    CLERK_ISSUER_URL: HttpUrl
    CLERK_PUBLIC_API_KEY: str
    CLERK_SECRET_API_KEY: SecretStr
    CLERK_FRONTEND_API_URL: HttpUrl

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


API_SETTINGS: Final = APISettings()  # pyright: ignore[reportCallIssue]
