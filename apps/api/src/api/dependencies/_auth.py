from collections.abc import Iterator
from typing import Annotated

import jwt
from db import models, queries
from fastapi import Depends
from fastapi.exceptions import HTTPException
from fastapi.security import OAuth2AuthorizationCodeBearer

from api._settings import API_SETTINGS
from api.dependencies._db import DEPENDS_DB_SCOPED_SESSION
from api.schemas.clerk import ClerkJWTSchema

JWK_CLIENT = jwt.PyJWKClient(str(API_SETTINGS.CLERK_JWKS_URL))
OAUTH2 = OAuth2AuthorizationCodeBearer(
    authorizationUrl=str(API_SETTINGS.CLERK_FRONTEND_API_URL) + "/oauth/authorize",
    tokenUrl=str(API_SETTINGS.CLERK_FRONTEND_API_URL) + "/oauth/token",
)


def depends_jwt(token: Annotated[str, Depends(OAUTH2)]) -> Iterator[ClerkJWTSchema]:
    """Dependency to get the JWT token from the request.

    This will verify the token and return the decoded JWT token."""
    try:
        signing_key = JWK_CLIENT.get_signing_key_from_jwt(token)
    except jwt.exceptions.PyJWKClientError as ex:
        raise HTTPException(
            status_code=401,
            detail="Error fetching signing key from CLERK",
        ) from ex

    try:
        validated_token = ClerkJWTSchema.model_validate(
            jwt.decode(  # pyright: ignore[reportUnknownMemberType]
                token,
                key=signing_key.key,
                algorithms=["RS256"],
                options={
                    "verify_aud": True,
                    "verify_nfb": True,
                    "verify_iat": True,
                    "verify_exp": True,
                    "verify_iss": True,
                },
                issuer=str(API_SETTINGS.CLERK_ISSUER_URL).removesuffix("/"),
            )
        )
    except jwt.exceptions.ExpiredSignatureError as ex:
        raise HTTPException(
            status_code=401,
            detail="""Your session has expired. Please log in again to continue.""",
        ) from ex
    except jwt.exceptions.InvalidTokenError as ex:
        # This is due to a malformed token which is most likely an attack
        raise HTTPException(
            status_code=401,
            detail="""Invalid login attempt.""",
        ) from ex
    except ValueError as ex:
        # Bad clerk versioning probably
        raise HTTPException(
            status_code=401,
            detail="""Invalid login attempt.""",
        ) from ex

    print(validated_token)
    yield validated_token


DEPENDS_JWT = Annotated[ClerkJWTSchema, Depends(depends_jwt)]


def depends_current_user_id(
    token: DEPENDS_JWT, db_session: DEPENDS_DB_SCOPED_SESSION
) -> Iterator[int]:
    """Dependency to get the current user from the JWT token.

    This will return the user information from the JWT token."""
    clerk_user_id = token.sub
    user_id = queries.get_user_id_by_clerk_id(
        clerk_user_id=clerk_user_id,
        db_session=db_session,
    )

    if user_id is None:
        raise HTTPException(
            status_code=401,
            detail="User not found",
        )

    yield user_id


DEPENDS_CURRENT_USER_ID = Annotated[int, Depends(depends_current_user_id)]


def depends_current_user(
    token: DEPENDS_JWT, db_session: DEPENDS_DB_SCOPED_SESSION
) -> Iterator[models.Users]:
    """Dependency to get the current user from the JWT token.

    This will return the user information from the JWT token."""
    clerk_user_id = token.sub
    user = queries.get_user_by_clerk_id(
        clerk_user_id=clerk_user_id,
        db_session=db_session,
    )

    if user is None:
        raise HTTPException(
            status_code=401,
            detail="User not found",
        )

    yield user


DEPENDS_CURRENT_USER = Annotated[models.Users, Depends(depends_current_user)]
