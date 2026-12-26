from ai_evaluator.interfaces import IAIEvaluator
from ai_evaluator.schemas import GradingSummary

KATA_KUNCI = ["tujuan", "peserta", "pemateri", "materi", "jadwal"]


class MockAIEvaluator(IAIEvaluator):
    """Simulasi AI: mencocokkan deskripsi acara dengan isi proposal ideal."""

    def evaluate(self, proposal: dict) -> GradingSummary:
        teks = proposal["deskripsi"].lower()
        ada = [k for k in KATA_KUNCI if k in teks]
        kurang = [k for k in KATA_KUNCI if k not in teks]
        skor = len(ada) / len(KATA_KUNCI)
        grade = "A" if skor >= 0.8 else "B" if skor >= 0.6 else "C" if skor >= 0.4 else "D"
        catatan = "Proposal lengkap" if not kurang else "Belum menjelaskan: " + ", ".join(kurang)
        return GradingSummary(grade=grade, similarity_score=skor, notes=catatan)


class UnstableEvaluator(IAIEvaluator):
    """Pembungkus untuk menguji retry: gagal sebanyak `jumlah_gagal` kali."""

    def __init__(self, asli: IAIEvaluator, jumlah_gagal: int):
        self.asli = asli
        self.sisa_gagal = jumlah_gagal

    def evaluate(self, proposal: dict) -> GradingSummary:
        if self.sisa_gagal > 0:
            self.sisa_gagal -= 1
            raise ConnectionError("Layanan AI tidak merespons")
        return self.asli.evaluate(proposal)
