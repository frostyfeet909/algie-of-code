from db import models, queries
from fastapi import APIRouter, HTTPException, UploadFile
from pydantic import HttpUrl

from api import crud, schemas
from api.dependencies import (
    DEPENDS_CURRENT_USER_ID,
    DEPENDS_DB_SCOPED_SESSION,
    DEPENDS_QUESTION,
)

QUESTIONS_ROUTER = APIRouter(tags=["questions"])


@QUESTIONS_ROUTER.post("/questions/{question_id}/answer")
def answer_question(
    db_session: DEPENDS_DB_SCOPED_SESSION,
    user_id: DEPENDS_CURRENT_USER_ID,
    question: DEPENDS_QUESTION,
    answer: schemas.QuestionCreateSchema,
) -> schemas.QuestionAnswerSchema:
    if not question.is_answered:
        raise HTTPException(
            status_code=400,
            detail="Question is not yet marked as answered.",
        )

    is_correct = question.answer == answer

    user_answer = queries.create_or_get_user_answer(
        db_session, user_id=user_id, question_id=question.id
    )

    user_answer.is_answered = user_answer.is_answered and is_correct
    queries.create_user_answer(db_session, user_answer, commit=True)

    return schemas.QuestionAnswerSchema(is_answered=user_answer.is_answered)
