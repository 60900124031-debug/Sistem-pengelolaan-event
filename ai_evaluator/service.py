import time

from ai_evaluator.interfaces import IAIEvaluator
from ai_evaluator.logger import write_log
from ai_evaluator.schemas import EvaluationResult, GradingSummary

MAX_RETRY = 3


class EvaluationService:
    def __init__(self, evaluator: IAIEvaluator, fallback: IAIEvaluator, sleep=time.sleep):
        self.evaluator = evaluator
        self.fallback = fallback
        self.sleep = sleep

    def _validate(self, hasil, sumber):
        data = GradingSummary.model_validate(hasil, from_attributes=True)
        return EvaluationResult(**data.model_dump(), sumber=sumber)

    def evaluate(self, proposal: dict) -> EvaluationResult:
        # 1 percobaan awal + maksimal 3 retry
        for percobaan in range(1, MAX_RETRY + 2):
            try:
                hasil = self._validate(self.evaluator.evaluate(proposal), "ai")
                write_log("ai_evaluator", percobaan, "berhasil")
                return hasil
            except Exception as error:
                write_log("ai_evaluator", percobaan, "gagal", pesan=str(error))
                if percobaan <= MAX_RETRY:
                    self.sleep(2 ** (percobaan - 1))  # 1, 2, 4 detik

        hasil = self._validate(self.fallback.evaluate(proposal), "cadangan")
        write_log("fallback_evaluator", 1, "berhasil", fallback=True)
        return hasil
