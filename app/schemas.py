from datetime import datetime

from pydantic import BaseModel, ValidationError, Field


class QuestionBase(BaseModel):
    """Базовая схема вопроса (общие поля)"""

    topic: str = Field(..., min_length=2, max_length=50, description="Тема вопроса")
    text: str = Field(..., min_length=5, max_length=1000, description="Текст вопроса")
    difficulty: int = Field(1, ge=1, le=5, description="Сложность от 1 до 5")


class QuestionCreate(QuestionBase):
    """Схема для создания вопроса (то, что присылает клиент)"""

    pass


class QuestionResponse(QuestionBase):
    id: int

    model_config = {'from_attributes': True}


class AnswerBase(BaseModel):
    """Базовая схема ответа (общие поля)"""

    text: str = Field(..., min_length=1, max_length=5000)


class AnswerCreate(AnswerBase):
    pass


class AnswerResponse(AnswerBase):
    pass


class QuestionWithAnswers(QuestionBase):
    id: int
    answers: list[AnswerBase]


class QuestionShort(BaseModel):
    """Короткая версия для списка"""

    id: int
    topic: str
    text: str


class QuestionFull(QuestionBase):

    id: int
    answers: list[AnswerResponse]
    created_at: datetime


class EvaluationResponse(BaseModel):
    answer_id: int
    evaluation: dict
