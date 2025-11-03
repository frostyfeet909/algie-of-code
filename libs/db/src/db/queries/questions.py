from typing import TYPE_CHECKING

from sqlalchemy import select

from db.models import AdventQuestions

if TYPE_CHECKING:
    from sqlalchemy.orm import Session


def get_question(
    db_session: Session, question_id: int, *, lock: bool = False
) -> AdventQuestions | None:
    query = select(AdventQuestions).where(AdventQuestions.id == question_id).limit(1)

    if lock:
        query = query.with_for_update()

    return db_session.execute(query).scalars().one_or_none()
