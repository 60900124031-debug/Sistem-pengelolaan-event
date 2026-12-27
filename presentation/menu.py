"""Tampilan terminal sederhana. Jalankan: python -m presentation.menu"""
from business_logic.exceptions import DomainError
from business_logic.service import EventService
from data_access.database import Base, SessionLocal, engine
from data_access.repository import EventRepository


def main():
    Base.metadata.create_all(engine)
    while True:
        pilihan = input("\n1. Lihat acara  2. Tambah acara  0. Keluar\nPilih: ")
        if pilihan == "0":
            break
        with SessionLocal() as db:
            service = EventService(EventRepository(db))
            try:
                if pilihan == "1":
                    for e in service.list_events():
                        print(f"{e.id}. {e.nama} | {e.lokasi} | {e.tanggal}")
                elif pilihan == "2":
                    from presentation.schemas import EventIn

                    data = EventIn(
                        nama=input("Nama: "),
                        lokasi=input("Lokasi: "),
                        tanggal=input("Tanggal (YYYY-MM-DD): "),
                        jam_mulai=input("Jam mulai (HH:MM): "),
                        jam_selesai=input("Jam selesai (HH:MM): "),
                    )
                    service.create_event(data.model_dump())
                    print("Acara tersimpan")
            except (DomainError, ValueError) as error:
                print(f"Gagal: {error}")


if __name__ == "__main__":
    main()
