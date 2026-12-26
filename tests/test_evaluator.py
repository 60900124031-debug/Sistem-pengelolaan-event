import unittest
from unittest.mock import patch

from ai_evaluator.fallback import RuleBasedEvaluator
from ai_evaluator.mock import MockAIEvaluator, UnstableEvaluator
from ai_evaluator.service import EvaluationService

PROPOSAL = {"nama": "Seminar AI", "deskripsi": "Tujuan, peserta, pemateri, materi, jadwal"}


@patch("ai_evaluator.service.write_log")
class TestEvaluation(unittest.TestCase):
    def run_with(self, jumlah_gagal):
        self.jeda = []
        evaluator = UnstableEvaluator(MockAIEvaluator(), jumlah_gagal)
        service = EvaluationService(evaluator, RuleBasedEvaluator(), sleep=self.jeda.append)
        return service.evaluate(PROPOSAL)

    def test_berhasil_percobaan_awal(self, _):
        hasil = self.run_with(0)
        self.assertEqual((hasil.sumber, hasil.grade, self.jeda), ("ai", "A", []))

    def test_gagal_sementara_lalu_berhasil(self, _):
        self.assertEqual(self.run_with(2).sumber, "ai")
        self.assertEqual(self.jeda, [1, 2])

    def test_batas_retry_lalu_fallback(self, log):
        self.assertEqual(self.run_with(4).sumber, "cadangan")
        self.assertEqual(self.jeda, [1, 2, 4])
        self.assertEqual(log.call_count, 5)


if __name__ == "__main__":
    unittest.main()
