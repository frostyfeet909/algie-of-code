from typing import TYPE_CHECKING

from sqlalchemy import delete, select

from db.models import UserInputs

if TYPE_CHECKING:
    from collections.abc import Sequence

    from sqlalchemy.orm import Session


def list_user_inputs_for_question(
    db_session: Session, user_id: int, question_id: int, *, lock: bool = False
) -> Sequence[UserInputs]:
    query = select(UserInputs).where(
        UserInputs.advent_question_id == question_id, UserInputs.created_by == user_id
    )

    if lock:
        query = query.with_for_update()

    return db_session.execute(query).scalars().all()


def get_user_input(
    db_session: Session, user_input_id: int, *, lock: bool = False
) -> UserInputs | None:
    query = select(UserInputs).where(UserInputs.id == user_input_id).limit(1)

    if lock:
        query = query.with_for_update()

    return db_session.execute(query).scalars().one_or_none()


def create_user_input(
    db_session: Session, user_input: UserInputs, *, commit: bool = False
) -> UserInputs:
    db_session.add(user_input)

    if commit:
        db_session.commit()
        db_session.refresh(user_input)

    return user_input


def delete_user_input(
    db_session: Session, user_input_id: int, user_id: int, *, commit: bool = False
) -> None:
    query = delete(UserInputs).where(
        UserInputs.id == user_input_id, UserInputs.created_by == user_id
    )

    db_session.execute(query)

    if commit:
        db_session.commit()
