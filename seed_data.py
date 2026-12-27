"""Mengisi data contoh untuk demo. Jalankan: python seed_data.py"""
from datetime import date, time

from business_logic.service import EventService
from data_access.database import Base, SessionLocal, engine
from data_access.repository import EventRepository

CONTOH = [
    ("Seminar Kecerdasan Buatan", "Auditorium Kampus", date(2027, 1, 16),
     "Tujuan mengenalkan AI. Peserta mahasiswa. Pemateri dosen. Materi dasar AI. Jadwal pagi.", 50000, 100),
    ("Workshop Desain Web", "Lab Komputer 2", date(2027, 2, 6),
     "Tujuan praktik desain. Peserta pemula. Materi HTML dan CSS.", 75000, 40),
    ("Pelatihan Git dan GitHub", "Ruang Kelas B201", date(2027, 2, 20),
     "Peserta belajar kolaborasi kode.", 25000, 60),
]

Base.metadata.create_all(engine)
with SessionLocal() as db:
    service = EventService(EventRepository(db))
    ada = {acara.nama for acara in service.list_events()}
    for nama, lokasi, tanggal, deskripsi, harga, kuota in CONTOH:
        if nama in ada:
            continue
        acara = service.create_event(
            {"nama": nama, "lokasi": lokasi, "tanggal": tanggal, "deskripsi": deskripsi,
             "jam_mulai": time(9, 0), "jam_selesai": time(12, 0)}
        )
        service.add_ticket(acara.id, {"nama": "Reguler", "harga": harga, "sisa_kuota": kuota})
        print("Ditambahkan:", nama)
