import unittest

from fastapi.testclient import TestClient

from main import app


class TestRendering(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)

    def test_csr_mengambil_data_lewat_javascript(self):
        r = self.client.get("/csr")
        self.assertEqual(r.status_code, 200)
        self.assertIn('fetch("/api/catalog")', r.text)

    def test_ssr_tidak_menunggu_javascript(self):
        r = self.client.get("/ssr")
        self.assertEqual(r.status_code, 200)
        self.assertNotIn("Memuat data", r.text)


if __name__ == "__main__":
    unittest.main()
