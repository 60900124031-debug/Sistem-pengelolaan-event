from ai_evaluator.interfaces import IAIEvaluator
from ai_evaluator.schemas import GradingSummary


class RuleBasedEvaluator(IAIEvaluator):
    """Layanan cadangan: aturan lokal sederhana berdasarkan panjang deskripsi."""

    def evaluate(self, proposal: dict) -> GradingSummary:
        jumlah_kata = len(proposal["deskripsi"].split())
        skor = min(jumlah_kata / 50, 1.0)
        grade = "B" if skor >= 0.6 else "C" if skor >= 0.3 else "D"
        return GradingSummary(
            grade=grade,
            similarity_score=round(skor, 2),
            notes=f"Penilaian cadangan dari {jumlah_kata} kata, perlu diperiksa panitia",
        )
