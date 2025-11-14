from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from core.models import db_helper
from repositories.question_repository import QuestionRepository
from schemas.question_schema import QuestionCreate, QuestionRead, QuestionWithAnswers


class QuestionService:
    def __init__(self, question_repo: QuestionRepository):
        self.question_repo = question_repo

    async def create_question(self, question_data: QuestionCreate) -> QuestionRead:
        """Создание вопроса."""
        result = await self.question_repo.create_question(question_data.text)
        return QuestionRead.model_validate(result)

    async def get_question_by_id(self, question_id: int) -> QuestionWithAnswers | None:
        """Поиск вопроса по ID."""
        question = await self.question_repo.get_question_by_id(question_id)
        if question:
            return QuestionWithAnswers.model_validate(question)
        return None

    async def get_all_questions(self) -> list[QuestionRead]:
        """Получение всех вопросов (вместе с ответами)."""
        questions = await self.question_repo.get_all_questions()
        return [
            QuestionRead.model_validate(q)
            for q in questions
        ]

    async def delete_question(self, question_id: int) -> bool:
        """Удаление вопроса."""
        return await self.question_repo.delete_question(question_id)


async def get_question_service(
    session: Annotated[AsyncSession, Depends(db_helper.session_getter)],
) -> QuestionService:
    """
    Вспомогательная функция инициализации QuestionService.
    """
    question_repo = QuestionRepository(session=session)
    return QuestionService(question_repo=question_repo)
