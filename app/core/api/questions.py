from typing import Annotated

from app.core.config import settings
from app.core.schemas import QuestionCreate, QuestionRead, QuestionWithAnswers
from app.core.services.question_service import (QuestionService,
                                            get_question_service)
from fastapi import APIRouter, Depends, HTTPException, Path, status

from app.logger import api_logger

router = APIRouter(
    prefix=settings.api.questions,
    tags=["questions"],
)


@router.get(
    "/",
    response_model=list[QuestionRead],
    status_code=status.HTTP_200_OK,
    summary="Получить список вопросов.",
)
async def get_questions(
    question_service: Annotated[QuestionService, Depends(get_question_service)],
):
    """Получить список вопросов"""
    question = await question_service.get_all_questions()
    api_logger.info(f"Список вопросов получен! Кол-во {len(question)} шт",)
    return question


@router.post(
    "/",
    response_model=QuestionRead,
    status_code=status.HTTP_201_CREATED,
    summary="Создать новый вопрос.",
)
async def create_question(
    question_data: QuestionCreate,
    question_service: Annotated[QuestionService, Depends(get_question_service)],
):
    """Создать новый вопрос"""
    question = await question_service.create_question(question_data)
    api_logger.info(f"Создан вопрос - ID {question.id}",)
    return question


@router.get(
    "/{question_id}/",
    response_model=QuestionWithAnswers,
    status_code=status.HTTP_200_OK,
    summary="Получить вопрос и все ответы на него.",
)
async def get_question_by_id(
    question_id: int,
    service: Annotated[QuestionService, Depends(get_question_service)],
):
    question = await service.get_question_by_id(question_id)
    if not question:
        api_logger.warning(f"Вопрос не найден по ID {question_id}. ")
        raise HTTPException(status_code=404, detail="Вопрос не найден.")
    api_logger.info(f"Вопрос найден! ID {question_id}")
    return question


@router.delete(
    "/{question_id}/", status_code=status.HTTP_200_OK, summary="Удалить вопрос по ID."
)
async def delete_question(
    question_id: Annotated[int, Path(description="ID вопроса")],
    question_service: Annotated[QuestionService, Depends(get_question_service)],
) -> bool:
    """Удалить вопрос по ID."""
    question = await question_service.delete_question(question_id=question_id)
    if not question:
        api_logger.warning(f"Вопрос не найден, для удаления ID {question_id}")
        raise HTTPException(status_code=404, detail="Вопрос не найден.")
    api_logger.info(f"Удалён вопрос ID {question_id}")
    return question
