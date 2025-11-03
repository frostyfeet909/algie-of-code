from typing import Any, Literal

from ._base import BaseSchema


class _ClerkJTWTInBuiltSchema(BaseSchema):
    azp: str
    exp: int
    fva: list[int]
    iat: int
    iss: str
    nbf: int
    sid: str
    sts: str
    sub: str
    v: int
    fea: Any | None = None


class _ClerkJWTCustomSchema(BaseSchema):
    iv: Literal[1]


class ClerkJWTSchema(_ClerkJTWTInBuiltSchema, _ClerkJWTCustomSchema):
    pass
