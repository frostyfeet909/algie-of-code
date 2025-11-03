from sqlalchemy import ForeignKey, Index
from sqlalchemy.orm import Mapped, mapped_column

from db.models._base import Base
from db.models._mixin import AuditAtMixin, CreatableMixin, IdSerialMixin


class AdventQuestions(Base, IdSerialMixin, AuditAtMixin):
    __tablename__ = "advent_questions"
    __table__args__ = (Index(None, "advent_year", "day", "part", unique=True),)

    year: Mapped[int]
    day: Mapped[int]
    part: Mapped[int]
    answer: Mapped[str | None]
    debug: Mapped[str | None]
    is_locked: Mapped[bool] = mapped_column(default=True)
    is_answered: Mapped[bool] = mapped_column(default=False)


class UserInputs(Base, IdSerialMixin, CreatableMixin):
    __tablename__ = "user_inputs"
    __table_args__ = (Index(None, "s3_bucket", "s3_key", unique=True),)

    name: Mapped[str]
    s3_bucket: Mapped[str]
    s3_key: Mapped[str]
    advent_question_id: Mapped[int] = mapped_column(ForeignKey("advent_questions.id"))
