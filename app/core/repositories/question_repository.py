from sqlalchemy.exc import SQLAlchemyError

from app.core.models import Question
from sqlalchemy import delete, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.logger import repositories_logger


class QuestionRepository:
    def __init__(self, session: AsyncSession):
        self._session = session

    async def create_question(self, text: str) -> Question:
        """
        Создаем вопрос.
        """
        try:
            question = Question(text=text)
            self._session.add(question)
            await self._session.commit()
            await self._session.refresh(question)
            return question
        except SQLAlchemyError as e:
            repositories_logger.error("Ошибка при создании вопроса %s", e, exc_info=True)
            await self._session.rollback()
            raise
        except Exception as e:
            repositories_logger.error("Неожиданная ошибка при создании вопроса %s", e, exc_info=True)
            await self._session.rollback()
            raise

    async def get_question_by_id(self, question_id: int) -> Question | None:
        """
        Получаем вопрос по ID.
        """
        try:
            result = await self._session.execute(
                select(Question)
                .options(selectinload(Question.answers))
                .where(Question.id == question_id)
            )
            return result.scalar_one_or_none()
        except SQLAlchemyError as e:
            repositories_logger.error("Ошибка при получении вопроса %s", e, exc_info=True)
            await self._session.rollback()
            raise
        except Exception as e:
            repositories_logger.error("Неожиданная ошибка при получении вопроса %s", e, exc_info=True)
            await self._session.rollback()
            raise

    async def get_all_questions(self) -> list[Question]:
        """
        Получаем все вопросы.
        """
        try:
            result = await self._session.execute(select(Question))
            return list(result.scalars().all())
        except SQLAlchemyError as e:
            repositories_logger.error("Ошибка при получении вопросов %s", e, exc_info=True)
            await self._session.rollback()
            raise
        except Exception as e:
            repositories_logger.error("Неожиданная ошибка при создании вопроса %s", e, exc_info=True)
            await self._session.rollback()
            raise

    async def delete_question(self, question_id: int) -> bool:
        """
        Ищем вопрос, если найден, удаляем.
        (каскадом удаляются все ответы).
        """
        try:
            existing = await self._session.execute(
                select(Question).where(Question.id == question_id)
            )
            if not existing.scalars().first():
                return False
            await self._session.execute(delete(Question).where(Question.id == question_id))
            await self._session.commit()
            return True
        except SQLAlchemyError as e:
            repositories_logger.error("Ошибка при удалении вопроса %s", e, exc_info=True)
            await self._session.rollback()
            raise
        except Exception as e:
            repositories_logger.error("Неожиданная ошибка при создании вопроса %s", e, exc_info=True)
            await self._session.rollback()
            raise
