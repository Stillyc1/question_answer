from __future__ import annotations

from datetime import datetime

from pydantic import Field

from .base_schema import Base


class AnswerCreate(Base):
    user_id: str = Field(
        ..., min_length=1, max_length=200, description="Идентификатор пользователя"
    )
    text: str = Field(..., min_length=1, max_length=2000, description="Текст ответа")


class AnswerRead(Base):
    id: int
    question_id: int
    user_id: str
    text: str
    created_at: datetime
