from contextlib import contextmanager
from typing import TYPE_CHECKING

from config import AdventSettings
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

if TYPE_CHECKING:
    from collections.abc import Generator

advent_session: sessionmaker[Session] | None = None


@contextmanager
def hold_db_scoped_session() -> Generator[Session]:
    """Context manager to hold a scoped session for the duration of the context."""
    session = get_db()
    try:
        yield session
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()


def get_db() -> Session:
    global advent_session

    if advent_session is None:
        core_settings = AdventSettings()  # pyright: ignore[reportCallIssue] Loaded from env
        advent_session = sessionmaker(
            autocommit=False,
            autoflush=False,
            expire_on_commit=False,
            bind=create_engine(str(core_settings.ADVENT_DB), pool_pre_ping=True),
        )

    return advent_session()
