from __future__ import annotations

from datetime import datetime
from typing import List

from pydantic import Field

from .answer_schema import AnswerRead
from .base_schema import Base


class QuestionCreate(Base):
    text: str = Field(..., min_length=1, max_length=2000, description="Текст вопроса")


class QuestionRead(Base):
    id: int
    text: str
    created_at: datetime


class QuestionWithAnswers(QuestionRead):
    answers: List[AnswerRead] = []
