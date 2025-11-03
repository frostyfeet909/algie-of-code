from ._base import BaseSchema


class QuestionCreateSchema(BaseSchema):
    answer: str


class QuestionAnswerSchema(BaseSchema):
    is_answered: bool
