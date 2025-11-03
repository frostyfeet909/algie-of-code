from sqlalchemy import ForeignKey, Index
from sqlalchemy.orm import Mapped, mapped_column

from db.models._base import Base
from db.models._mixin import AuditAtMixin, IdSerialMixin


class Users(Base, IdSerialMixin, AuditAtMixin):
    __tablename__ = "users"

    is_superuser: Mapped[bool] = mapped_column(default=False)
    clerk_user_id: Mapped[str] = mapped_column(unique=True, index=True)


class UserQuestions(Base, IdSerialMixin, AuditAtMixin):
    __tablename__ = "user_questions"
    __table__args__ = (Index(None, "user_id", "advent_question_id", unique=True),)

    is_answered: Mapped[bool] = mapped_column(default=False)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    advent_question_id: Mapped[int] = mapped_column(ForeignKey("advent_questions.id"))
