from enum import StrEnum


class Environment(StrEnum):
    """Enum for different environments."""

    LOCAL = "local"
    TEST = "testing"
    STAG = "staging"
    PROD = "production"
