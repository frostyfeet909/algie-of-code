from datetime import datetime

from sqlalchemy import Boolean, DateTime, ForeignKey, Identity, Integer, sql
from sqlalchemy.orm import (
    Mapped,
    declarative_mixin,
    mapped_column,
)
from sqlalchemy.sql import func


@declarative_mixin
class Mixin:
    pass


@declarative_mixin
class CreatableAtMixin(Mixin):
    """Mixin for models that are created in the database."""

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
        default=func.now(),
    )


@declarative_mixin
class CreatableMixin(CreatableAtMixin):
    """Mixin for models that are created by a user in the database."""

    created_by: Mapped[int] = mapped_column(ForeignKey("users.id"))


@declarative_mixin
class UpdatableAtMixin(Mixin):
    """Mixin for models that are updated in the database."""

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_onupdate=func.now(),
        onupdate=func.now(),
        nullable=True,
    )


@declarative_mixin
class UpdatableMixin(UpdatableAtMixin):
    """Mixin for models that are updated by a user in the database."""

    updated_by: Mapped[int | None] = mapped_column(ForeignKey("users.id"))


@declarative_mixin
class AuditAtMixin(CreatableAtMixin, UpdatableAtMixin):
    """Mixin for models that are audited in the database."""


@declarative_mixin
class AuditMixin(CreatableMixin, UpdatableMixin):
    """Mixin for models that are audited in the database."""


@declarative_mixin
class DeletableSoftAtMixin(Mixin):
    """Mixin for models that are soft-deleted in the database."""

    is_active: Mapped[bool] = mapped_column(
        Boolean, server_default=sql.true(), nullable=False
    )
    deleted_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True), nullable=True
    )


@declarative_mixin
class DeletableSoftMixin(DeletableSoftAtMixin):
    """Mixin for models that are soft-deleted in the database."""

    deleted_by: Mapped[int | None] = mapped_column(ForeignKey("users.id"))


@declarative_mixin
class IdSerialMixin(Mixin):
    id: Mapped[int] = mapped_column(Integer, Identity(), primary_key=True)
