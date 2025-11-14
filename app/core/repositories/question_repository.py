from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, delete
from sqlalchemy.orm import selectinload

from core.models import Question


class QuestionRepository:
    def __init__(self, session: AsyncSession):
        self._session = session

    async def create_question(self, text: str) -> Question:
        """
        Создаем вопрос.
        """
        question = Question(text=text)
        self._session.add(question)
        await self._session.commit()
        await self._session.refresh(question)
        return question

    async def get_question_by_id(self, question_id: int) -> Question | None:
        """
        Получаем вопрос по ID.
        """
        result = await self._session.execute(
            select(Question)
            .options(selectinload(Question.answers))
            .where(Question.id == question_id)
        )
        return result.scalar_one_or_none()

    async def get_all_questions(self) -> list[Question]:
        """
        Получаем все вопросы.
        """
        result = await self._session.execute(select(Question))
        return list(result.scalars().all())

    async def delete_question(self, question_id: int) -> bool:
        """
        Ищем вопрос, если найден, удаляем.
        (каскадом удаляются все ответы).
        """
        existing = await self._session.execute(
            select(Question).where(Question.id == question_id)
        )
        if not existing.scalars().first():
            return False
        await self._session.execute(
            delete(Question).where(Question.id == question_id)
        )
        await self._session.commit()
        return True
