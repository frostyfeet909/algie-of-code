from collections.abc import Iterator
from typing import Annotated

from db import hold_db_scoped_session
from fastapi import Depends
from sqlalchemy.orm import Session


def depends_db_scoped_session() -> Iterator[Session]:
    with hold_db_scoped_session() as session:
        yield session


DEPENDS_DB_SCOPED_SESSION = Annotated[Session, Depends(depends_db_scoped_session)]
