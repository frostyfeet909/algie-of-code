from fastapi import Depends, FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import ORJSONResponse

from api._settings import API_SETTINGS
from api.dependencies import depends_jwt
from api.routes import PROTECTED_ROUTERS, UNPROTECTED_ROUTERS

if not API_SETTINGS.IS_DOCS_ENVIRONMENT:
    app = FastAPI(
        debug=not API_SETTINGS.IS_SECURE_ENVIRONMENT,
        default_response_class=ORJSONResponse,
        docs_url=None,
        redoc_url=None,
        openapi_url=None,
    )
else:
    app = FastAPI(
        debug=not API_SETTINGS.IS_SECURE_ENVIRONMENT,
        default_response_class=ORJSONResponse,
    )

# Mount Routers
for U_API_ROUTER in UNPROTECTED_ROUTERS:
    app.include_router(U_API_ROUTER)

for P_API_ROUTER in PROTECTED_ROUTERS:
    app.include_router(P_API_ROUTER, dependencies=[Depends(depends_jwt)])

# Mount Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        str(origin).removesuffix("/") for origin in API_SETTINGS.ALLOWED_ORIGINS
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.exception_handler(HTTPException)
async def http_exception_handler(
    _request: Request, exc: HTTPException
) -> ORJSONResponse:
    return ORJSONResponse(
        status_code=exc.status_code,
        content={
            "name": getattr(exc, "error", None),
            "detail": exc.detail,
            "traceback": getattr(exc, "traceback", None),
        },
    )


def main() -> None:
    import uvicorn  # noqa: PLC0415

    uvicorn.run(
        "api.main:app",
        host="0.0.0.0",  # noqa: S104
        port=8000,
        reload=True,
        log_level="debug",
    )


if __name__ == "__main__":
    main()
