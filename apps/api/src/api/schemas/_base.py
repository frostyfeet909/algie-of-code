from datetime import datetime

from pydantic import BaseModel, ConfigDict


class BaseSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)


class IdSerialSchemaMixin(BaseModel):
    id: int


class CreatedAtSchemaMixin(BaseModel):
    created_at: datetime


class CreatedSchemaMixin(CreatedAtSchemaMixin):
    created_by: int


class UpdatedAtSchemaMixin(BaseModel):
    updated_at: datetime


class UpdatedSchemaMixin(UpdatedAtSchemaMixin):
    updated_by: int | None


class DeletedAtSchemaMixin(BaseModel):
    deleted_at: datetime | None


class DeletedSchemaMixin(DeletedAtSchemaMixin):
    deleted_by: int | None


class AuditSchemaMixin(CreatedSchemaMixin, UpdatedSchemaMixin):
    pass


class AuditAtSchemaMixin(CreatedAtSchemaMixin, UpdatedAtSchemaMixin):
    pass
