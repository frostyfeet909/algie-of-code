from db import queries
from fastapi import APIRouter, HTTPException, UploadFile
from pydantic import HttpUrl

from api import crud, schemas
from api._constants import USER_INPUTS_PRESIGNED_URL_EXPIRATION_SECONDS
from api.dependencies import (
    DEPENDS_CURRENT_USER,
    DEPENDS_CURRENT_USER_ID,
    DEPENDS_DB_SCOPED_SESSION,
    DEPENDS_QUESTION,
    S3_CLIENT,
)

USER_INPUTS_ROUTER = APIRouter(tags=["user-inputs"])


@USER_INPUTS_ROUTER.get("/questions/{question_id}/user-inputs")
def list_user_inputs(
    db_session: DEPENDS_DB_SCOPED_SESSION,
    user_id: DEPENDS_CURRENT_USER_ID,
    question: DEPENDS_QUESTION,
) -> list[schemas.UserInputListSchema]:
    user_inputs: list[schemas.UserInputListSchema] = []
    for user_input in queries.list_user_inputs_for_question(
        db_session, user_id, question.id
    ):
        schema = schemas.UserInputListSchema.model_validate(user_input, extra="ignore")
        schema.url = HttpUrl(
            S3_CLIENT.generate_presigned_url(
                "get_object",
                Params={
                    "Bucket": user_input.s3_bucket,
                    "Key": user_input.s3_key,
                },
                ExpiresIn=USER_INPUTS_PRESIGNED_URL_EXPIRATION_SECONDS,
            )
        )

        user_inputs.append(schema)

    return user_inputs


@USER_INPUTS_ROUTER.post("/questions/{question_id}/user-inputs", status_code=201)
def create_user_input(
    db_session: DEPENDS_DB_SCOPED_SESSION,
    user: DEPENDS_CURRENT_USER,
    question: DEPENDS_QUESTION,
    payload: UploadFile,
) -> schemas.UserInputListSchema:
    if not (
        crud.check_user_can_create_input(
            db_session=db_session,
            user=user,
            question=question,
        )
    ):
        raise HTTPException(
            status_code=403,
            detail="User cannot create more inputs for this question.",
        )

    return crud.create_user_input(
        db_session=db_session,
        user_id=user.id,
        question_id=question.id,
        file=payload,
    )


@USER_INPUTS_ROUTER.delete("/user-inputs/{user_input_id}", status_code=204)
def delete_user_input(
    db_session: DEPENDS_DB_SCOPED_SESSION,
    user_id: DEPENDS_CURRENT_USER_ID,
    user_input_id: int,
) -> None:
    queries.delete_user_input(db_session, user_input_id, user_id, commit=True)
