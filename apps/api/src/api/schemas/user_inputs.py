from pydantic import HttpUrl

from ._base import BaseSchema, CreatedAtSchemaMixin, IdSerialSchemaMixin


class UserInputListSchema(BaseSchema, IdSerialSchemaMixin, CreatedAtSchemaMixin):
    name: str
    url: HttpUrl | None = None


class UserInputCreateSchema(BaseSchema):
    name: str
