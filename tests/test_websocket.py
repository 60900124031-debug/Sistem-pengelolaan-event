import unittest

from fastapi.testclient import TestClient

from main import app
from presentation.monitoring_routes import manager


def tunggu(ws, tipe):
    """Membaca pesan sampai menemukan tipe yang dicari."""
    while True:
        pesan = ws.receive_json()
        if pesan["tipe"] == tipe:
            return pesan


class TestWebSocket(unittest.TestCase):
    def setUp(self):
        manager.clients.clear()

    def test_jumlah_online_dan_pesan(self):
        client = TestClient(app)
        with client.websocket_connect("/ws") as ws1:
            self.assertEqual(tunggu(ws1, "online")["jumlah"], 1)
            tunggu(ws1, "pesan")  # "Pengguna bergabung"
            with client.websocket_connect("/ws") as ws2:
                self.assertEqual(tunggu(ws1, "online")["jumlah"], 2)
                tunggu(ws1, "pesan")
                ws2.send_text("Halo")
                pesan = tunggu(ws1, "pesan")
                self.assertEqual(pesan["isi"], "Halo")
                self.assertIn("waktu", pesan)


if __name__ == "__main__":
    unittest.main()
