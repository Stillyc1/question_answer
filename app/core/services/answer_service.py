from typing import Annotated

from app.core.models import db_helper
from app.core.repositories import AnswerRepository
from app.core.schemas import AnswerCreate, AnswerRead
from fastapi import Depends, HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.logger import services_logger


class AnswerService:
    def __init__(self, answer_repo: AnswerRepository):
        self.answer_repo = answer_repo

    async def create_answer(
        self, question_id: int, answer_data: AnswerCreate
    ) -> AnswerRead:
        """Создание ответа, связываем ответ с конкретным вопросом."""
        try:
            result = await self.answer_repo.create_answer(
                question_id=question_id,
                user_id=answer_data.user_id,
                text=answer_data.text,
            )
        except IntegrityError:
            services_logger.error(f"Передан не существующий ID {question_id} вопроса.")
            raise HTTPException(status_code=404, detail="Вопрос не найден.")
        return AnswerRead.model_validate(result)

    async def get_answer_by_id(self, answer_id: int) -> AnswerRead | None:
        """Находим ответ по ID"""
        answer = await self.answer_repo.get_answer_by_id(answer_id)
        if answer:
            return AnswerRead.model_validate(answer)
        return None

    async def delete_answer(self, answer_id: int) -> bool:
        """Удаление ответа."""
        return await self.answer_repo.delete_answer(answer_id)


async def get_answer_service(
    session: Annotated[AsyncSession, Depends(db_helper.session_getter)],
) -> AnswerService:
    """Вспомогательная функция инициализации AnswerService."""
    answer_repo = AnswerRepository(session=session)
    return AnswerService(answer_repo=answer_repo)
