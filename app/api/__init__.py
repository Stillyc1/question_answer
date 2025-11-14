from fastapi import APIRouter

from .answer import router as router_answer
from .questions import router as router_questions

router = APIRouter()
router.include_router(router_answer)
router.include_router(router_questions)
