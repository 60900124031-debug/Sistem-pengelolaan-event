from typing import Literal

from fastapi import APIRouter, Depends

from ai_evaluator.fallback import RuleBasedEvaluator
from ai_evaluator.mock import MockAIEvaluator, UnstableEvaluator
from ai_evaluator.schemas import EvaluationResult
from ai_evaluator.service import EvaluationService
from business_logic.service import EventService
from presentation.routes import get_service

router = APIRouter(prefix="/api")

# Jumlah kegagalan yang disimulasikan untuk keperluan pengujian
SIMULASI = {"normal": 0, "sementara": 2, "gagal": 4}


@router.post("/events/{event_id}/evaluate", response_model=EvaluationResult)
def evaluate_event(
    event_id: int,
    simulasi: Literal["normal", "sementara", "gagal"] = "normal",
    service: EventService = Depends(get_service),
):
    event = service.get_event(event_id)
    evaluator = UnstableEvaluator(MockAIEvaluator(), SIMULASI[simulasi])
    evaluation = EvaluationService(evaluator, RuleBasedEvaluator())
    return evaluation.evaluate({"nama": event.nama, "deskripsi": event.deskripsi})
