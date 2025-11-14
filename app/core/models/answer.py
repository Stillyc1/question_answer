from sqlalchemy import String, ForeignKey, Index
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base


class Answer(Base):
    """Модель ответа."""
    __tablename__ = "answers"

    question_id: Mapped[int] = mapped_column(
        ForeignKey(
            "questions.id",
            ondelete="CASCADE",
        ),
        nullable=False,
        index=True,
    )
    user_id: Mapped[str] = mapped_column(
        String(200),
        comment="Идентификатор пользователя.",
        nullable=False,
        index=True,
    )
    text: Mapped[str] = mapped_column(
        String(2000),
        comment='Текст ответа.'
    )
    question = relationship("Question", back_populates="answers", lazy="selectin")
