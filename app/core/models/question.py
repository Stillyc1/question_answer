from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base


class Question(Base):
    """Модель вопроса."""
    __tablename__ = "questions"

    text: Mapped[str] = mapped_column(
        String(2000),
        comment='Текст вопроса.'
    )
    answers = relationship(
        "Answer",
        back_populates="question",
        lazy="selectin"
    )
