from functools import cached_property

from pydantic import PostgresDsn, computed_field
from pydantic_settings import BaseSettings, SettingsConfigDict

from config.environment import Environment


class AdventSettings(BaseSettings):
    """This is the only config that should not be instantiated globally."""

    ENVIRONMENT: Environment
    VERSION: str = "0.0.1"
    ADVENT_DB: PostgresDsn

    @computed_field
    @cached_property
    def IS_SECURE_ENVIRONMENT(self) -> bool:
        return self.ENVIRONMENT not in {Environment.LOCAL}

    @computed_field
    @cached_property
    def IS_DOCS_ENVIRONMENT(self) -> bool:
        return self.ENVIRONMENT not in {
            Environment.STAG,
            Environment.PROD,
        }

    model_config = SettingsConfigDict(extra="ignore", env_file=".env")
