import os
import unittest
from datetime import date, timedelta

from dotenv import load_dotenv

# Pakai database khusus tes. Harus diatur SEBELUM aplikasi di-import.
load_dotenv()
URL_TES = os.getenv("TEST_DATABASE_URL", "")
if not URL_TES.endswith("_test"):
    raise RuntimeError("Isi TEST_DATABASE_URL di .env, nama database harus berakhiran _test")
os.environ["DATABASE_URL"] = URL_TES

from fastapi.testclient import TestClient  # noqa: E402

from data_access.database import Base, engine  # noqa: E402
from main import app  # noqa: E402

BESOK = (date.today() + timedelta(days=1)).isoformat()


def data_acara(**ubah):
    data = {"nama": "Seminar Tes", "lokasi": "Aula", "tanggal": BESOK,
            "jam_mulai": "09:00", "jam_selesai": "11:00"}
    return {**data, **ubah}


class TestAPI(unittest.TestCase):
    def setUp(self):
        Base.metadata.drop_all(engine)  # setiap tes mulai dari database kosong
        Base.metadata.create_all(engine)
        self.client = TestClient(app)

    def test_acara_valid(self):
        self.assertEqual(self.client.post("/api/events", json=data_acara()).status_code, 201)

    def test_nama_terlalu_pendek(self):
        r = self.client.post("/api/events", json=data_acara(nama="AI"))
        self.assertEqual(r.status_code, 400)

    def test_jadwal_bentrok(self):
        self.client.post("/api/events", json=data_acara())
        r = self.client.post("/api/events", json=data_acara(jam_mulai="11:30", jam_selesai="13:00"))
        self.assertEqual(r.status_code, 409)

    def test_kuota_habis(self):
        acara = self.client.post("/api/events", json=data_acara()).json()
        tiket = self.client.post(f"/api/events/{acara['id']}/tickets",
                                 json={"nama": "Reguler", "harga": 50000, "sisa_kuota": 1}).json()
        peserta = {"ticket_type_id": tiket["id"], "nama": "Budi",
                   "email": "budi@mail.com", "no_hp": "081234567890"}
        self.assertEqual(self.client.post("/api/registrations", json=peserta).status_code, 201)
        r = self.client.post("/api/registrations", json={**peserta, "email": "ani@mail.com"})
        self.assertEqual(r.status_code, 409)

    def test_nomor_hp_salah(self):
        peserta = {"ticket_type_id": 1, "nama": "Budi",
                   "email": "budi@mail.com", "no_hp": "12"}
        r = self.client.post("/api/registrations", json=peserta)
        self.assertEqual(r.status_code, 422)


if __name__ == "__main__":
    unittest.main()
