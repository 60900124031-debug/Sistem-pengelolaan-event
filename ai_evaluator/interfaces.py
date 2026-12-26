from abc import ABC, abstractmethod

from ai_evaluator.schemas import GradingSummary


class IAIEvaluator(ABC):
    @abstractmethod
    def evaluate(self, proposal: dict) -> GradingSummary:
        pass
