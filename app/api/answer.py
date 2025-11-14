from typing import Annotated

from fastapi import APIRouter, Depends, Path, HTTPException
from starlette import status

from core.config import settings
from schemas import AnswerCreate, AnswerRead
from services.answer_service import AnswerService, get_answer_service

router = APIRouter(
    prefix=settings.api.answers,
    tags=["answers"],
    # dependencies=[Depends(check_api_key)],
)


@router.post(
    "/questions/{question_id}/",
    response_model=AnswerRead,
    status_code=status.HTTP_201_CREATED,
    summary="Создать новый ответ."
)
async def create_answer(
    question_id: Annotated[int, Path(description="ID вопроса")],
    answer_data: AnswerCreate,
    answer_service: Annotated[AnswerService, Depends(get_answer_service)],
):
    """Создать новый ответ."""
    answer = await answer_service.create_answer(question_id=question_id, answer_data=answer_data)
    return answer


@router.get(
    "/{answer_id}/",
    response_model=AnswerRead,
    status_code=status.HTTP_200_OK,
    summary="Получить ответ по ID."
)
async def get_answer(
        answer_id: Annotated[int, Path(description="ID ответа")],
        answer_service: Annotated[AnswerService, Depends(get_answer_service)],
):
    """Получить ответ по ID."""
    answer = await answer_service.get_answer_by_id(answer_id=answer_id)
    if not answer:
        raise HTTPException(status_code=404, detail="Ответ не найден.")
    return answer


@router.delete(
    "/{answer_id}/",
    status_code=status.HTTP_200_OK,
    summary="Удалить ответ по ID."
)
async def delete_answer(
        answer_id: Annotated[int, Path(description="ID ответа")],
        answer_service: Annotated[AnswerService, Depends(get_answer_service)],
) -> bool:
    """Удалить ответ по ID."""
    answer = await answer_service.delete_answer(answer_id=answer_id)
    if not answer:
        raise HTTPException(status_code=404, detail="Ответ не найден.")
    return answer
