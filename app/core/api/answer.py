from typing import Annotated

from app.core.config import settings
from app.core.schemas import AnswerCreate, AnswerRead
from app.core.services import AnswerService, get_answer_service
from fastapi import APIRouter, Depends, HTTPException, Path
from starlette import status

from app.logger import api_logger

router = APIRouter(
    prefix=settings.api.answers,
    tags=["answers"],
    # dependencies=[Depends(check_api_key)],
)


@router.post(
    "/questions/{question_id}/",
    response_model=AnswerRead,
    status_code=status.HTTP_201_CREATED,
    summary="Создать новый ответ.",
)
async def create_answer(
    question_id: Annotated[int, Path(description="ID вопроса")],
    answer_data: AnswerCreate,
    answer_service: Annotated[AnswerService, Depends(get_answer_service)],
):
    """Создать новый ответ."""
    answer = await answer_service.create_answer(
        question_id=question_id, answer_data=answer_data
    )
    api_logger.info(f"Создан ответ (ID {answer.id}) на вопрос (ID {question_id})")
    return answer


@router.get(
    "/{answer_id}/",
    response_model=AnswerRead,
    status_code=status.HTTP_200_OK,
    summary="Получить ответ по ID.",
)
async def get_answer(
    answer_id: Annotated[int, Path(description="ID ответа")],
    answer_service: Annotated[AnswerService, Depends(get_answer_service)],
):
    """Получить ответ по ID."""
    answer = await answer_service.get_answer_by_id(answer_id=answer_id)
    if not answer:
        api_logger.warning(f"Ответ с ID {answer_id} не найден")
        raise HTTPException(status_code=404, detail="Ответ не найден.")
    api_logger.info(f"Получен ответ (ID {answer_id})")
    return answer


@router.delete(
    "/{answer_id}/", status_code=status.HTTP_200_OK, summary="Удалить ответ по ID."
)
async def delete_answer(
    answer_id: Annotated[int, Path(description="ID ответа")],
    answer_service: Annotated[AnswerService, Depends(get_answer_service)],
) -> bool:
    """Удалить ответ по ID."""
    answer = await answer_service.delete_answer(answer_id=answer_id)
    if not answer:
        api_logger.warning(f"Ответ с ID {answer_id} не найден")
        raise HTTPException(status_code=404, detail="Ответ не найден.")
    api_logger.info(f"Удален ответ (ID {answer_id})")
    return answer
