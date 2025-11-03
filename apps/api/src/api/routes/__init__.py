from typing import TYPE_CHECKING

from ._health import HEALTH_ROUTER
from ._questions import QUESTIONS_ROUTER
from ._user_inputs import USER_INPUTS_ROUTER

if TYPE_CHECKING:
    from fastapi import APIRouter

PROTECTED_ROUTERS: list[APIRouter] = [USER_INPUTS_ROUTER, QUESTIONS_ROUTER]
UNPROTECTED_ROUTERS: list[APIRouter] = [HEALTH_ROUTER]

__all__ = [
    "PROTECTED_ROUTERS",
    "UNPROTECTED_ROUTERS",
]
