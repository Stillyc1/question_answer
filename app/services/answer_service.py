from typing import Annotated

from fastapi import Depends, HTTPException
from fastapi.exceptions import ResponseValidationError
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from core.models import db_helper
from repositories.answer_repository import AnswerRepository
from schemas import AnswerRead, AnswerCreate


class AnswerService:
    def __init__(self, answer_repo: AnswerRepository):
        self.answer_repo = answer_repo

    async def create_answer(self, question_id: int, answer_data: AnswerCreate) -> AnswerRead:
        """Создание ответа, связываем ответ с конкретным вопросом."""
        try:
            result = await self.answer_repo.create_answer(
                question_id=question_id,
                user_id=answer_data.user_id,
                text=answer_data.text,
            )
        except IntegrityError:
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
