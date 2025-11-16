from sqlalchemy.exc import SQLAlchemyError

from app.core.models import Answer
from sqlalchemy import delete, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.logger import repositories_logger


class AnswerRepository:
    def __init__(self, session: AsyncSession):
        self._session = session

    async def create_answer(self, question_id: int, user_id: str, text: str) -> Answer:
        """
        Создаем ответ к определённому вопросу по ID.
        """
        answer = Answer(question_id=question_id, user_id=user_id, text=text)
        self._session.add(answer)
        await self._session.commit()
        await self._session.refresh(answer)
        return answer

    async def get_answer_by_id(self, answer_id: int) -> Answer | None:
        """
        Получаем ответ по ID.
        """
        try:
            result = await self._session.execute(
                select(Answer).where(Answer.id == answer_id)
            )
            return result.scalar_one_or_none()
        except SQLAlchemyError as e:
            repositories_logger.error("Ошибка при получении ответа %s", e, exc_info=True)
            await self._session.rollback()
            raise
        except Exception as e:
            repositories_logger.error("Неожиданная ошибка при создании вопроса %s", e, exc_info=True)
            await self._session.rollback()
            raise

    async def delete_answer(self, answer_id: int) -> bool:
        """
        Ищем ответ, если найден, удаляем.
        """
        try:
            existing = await self._session.execute(
                select(Answer).where(Answer.id == answer_id)
            )
            if not existing.scalars().first():
                return False
            await self._session.execute(delete(Answer).where(Answer.id == answer_id))
            await self._session.commit()
            return True
        except SQLAlchemyError as e:
            repositories_logger.error("Ошибка при удалении вопроса %s ", e, exc_info=True)
            await self._session.rollback()
            raise
        except Exception as e:
            repositories_logger.error("Неожиданная ошибка при создании вопроса %s", e, exc_info=True)
            await self._session.rollback()
            raise
