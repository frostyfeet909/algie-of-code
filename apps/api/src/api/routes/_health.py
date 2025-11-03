from typing import Literal

from fastapi import APIRouter

from api._settings import API_SETTINGS

HEALTH_ROUTER = APIRouter(tags=["health"])


@HEALTH_ROUTER.get("/health")
def get_health() -> Literal["OK"]:
    return "OK"


@HEALTH_ROUTER.get("/version")
def get_version() -> str:
    return API_SETTINGS.VERSION
