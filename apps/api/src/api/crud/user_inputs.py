from typing import TYPE_CHECKING

import uuid_utils
from db import models, queries

from api import schemas
from api._constants import MAX_USER_INPUTS_PER_QUESTION, S3_BUCKET_USER
from api.dependencies import (
    S3_CLIENT,
)

if TYPE_CHECKING:
    from fastapi import UploadFile
    from sqlalchemy.orm import Session


def create_user_input(
    db_session: Session,
    user_id: int,
    question_id: int,
    file: UploadFile,
) -> schemas.UserInputListSchema:
    uq = uuid_utils.uuid7()
    s3_key = f"user_inputs/{question_id}/{user_id}-{uq}"
    user_input = models.UserInputs(
        created_by=user_id,
        s3_key=s3_key,
        s3_bucket=S3_BUCKET_USER,
        advent_question_id=question_id,
    )
    queries.create_user_input(db_session, user_input)
    S3_CLIENT.upload_fileobj(
        Fileobj=file.file,
        Bucket=S3_BUCKET_USER,
        Key=s3_key,
    )

    return schemas.UserInputListSchema.model_validate(user_input, extra="ignore")


def check_user_can_create_input(
    db_session: Session,
    user: models.Users,
    question: models.AdventQuestions,
) -> bool:
    if user.is_superuser:
        return True

    if not queries.check_question_is_locked(db_session, question.id):
        return False

    if not queries.check_user_has_answered_question(db_session, user.id, question.id):
        return False

    advent_question_count = queries.count_user_inputs_for_question(
        db_session,
        user_id=user.id,
        advent_question_id=question.id,
    )

    return advent_question_count < MAX_USER_INPUTS_PER_QUESTION
