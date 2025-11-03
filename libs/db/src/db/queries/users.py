from typing import TYPE_CHECKING

from sqlalchemy import func, or_, select

from db.models import AdventQuestions, UserInputs, UserQuestions, Users

if TYPE_CHECKING:
    from sqlalchemy.orm import Session


def get_user_by_clerk_id(
    db_session: Session, clerk_user_id: str, *, lock: bool = False
) -> Users | None:
    query = select(Users).where(Users.clerk_user_id == clerk_user_id).limit(1)

    if lock:
        query = query.with_for_update()

    return db_session.execute(query).scalars().one_or_none()


def get_user_id_by_clerk_id(
    db_session: Session, clerk_user_id: str, *, lock: bool = False
) -> int | None:
    query = select(Users.id).where(Users.clerk_user_id == clerk_user_id).limit(1)

    if lock:
        query = query.with_for_update()

    return db_session.execute(query).scalars().one_or_none()


def create_user(db_session: Session, user: Users, *, commit: bool = False) -> Users:
    db_session.add(user)

    if commit:
        db_session.commit()
        db_session.refresh(user)

    return user


def count_user_inputs_for_question(
    db_session: Session,
    user_id: int,
    advent_question_id: int,
) -> int:
    query = (
        select(func.count())
        .where(
            UserInputs.created_by == user_id,
            UserInputs.advent_question_id == advent_question_id,
        )
        .select_from(UserInputs)
    )

    return db_session.execute(query).scalars().one()


def check_question_is_locked(db_session: Session, advent_question_id: int) -> bool:
    query = (
        select(AdventQuestions.is_locked)
        .where(AdventQuestions.id == advent_question_id)
        .limit(1)
    )

    return db_session.execute(query).scalars().one()


def check_user_has_answered_question(
    db_session: Session, user_id: int, advent_question_id: int
) -> bool:
    query = (
        select(UserQuestions.is_answered)
        .where(
            UserQuestions.user_id == user_id,
            UserQuestions.advent_question_id == advent_question_id,
        )
        .limit(1)
    )

    return bool(db_session.execute(query).scalars().one_or_none())


def create_user_answer(
    db_session: Session,
    user_question: UserQuestions,
    *,
    commit: bool = False,
) -> UserQuestions:
    db_session.add(user_question)

    if commit:
        db_session.commit()
        db_session.refresh(user_question)

    return user_question


def create_or_get_user_answer(
    db_session: Session,
    user_id: int,
    question_id: int,
    *,
    commit: bool = False,
    lock: bool = False,
) -> UserQuestions:
    query = (
        select(UserQuestions)
        .where(
            UserQuestions.user_id == user_id,
            UserQuestions.advent_question_id == question_id,
        )
        .limit(1)
    )

    if lock:
        query = query.with_for_update()

    user_question = db_session.execute(query).scalars().one_or_none()

    if user_question is None:
        user_question = UserQuestions(
            user_id=user_id,
            advent_question_id=question_id,
            is_answered=False,
        )
        db_session.add(user_question)

    if commit:
        db_session.commit()
        db_session.refresh(user_question)

    return user_question
