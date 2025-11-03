from typing import Annotated

from db import models, queries
from fastapi import Depends, HTTPException, Path

from api.dependencies._db import DEPENDS_DB_SCOPED_SESSION


def depends_question(
    db_session: DEPENDS_DB_SCOPED_SESSION,
    question_id: int = Path(...),
) -> models.AdventQuestions:
    question = queries.get_question(db_session, question_id, lock=False)

    if question is None:
        raise HTTPException(
            status_code=404,
            detail="Question not found.",
        )

    return question


DEPENDS_QUESTION = Annotated[models.AdventQuestions, Depends(depends_question)]
