import uuid
from datetime import date, datetime, time, timedelta

from business_logic.exceptions import (
    CheckInError,
    DuplicateRegistrationError,
    EventInUseError,
    InvalidEventError,
    NotFoundError,
    QuotaExceededError,
    ScheduleConflictError,
)
from business_logic.pricing import JavaPriceCalculator
from data_access.models import Event, Participant, Registration, TicketType

JEDA = timedelta(hours=1)


def geser(jam, selisih):
    """Menambah atau mengurangi jam tanpa melewati batas hari."""
    hari = date(2000, 1, 1)
    hasil = datetime.combine(hari, jam) + selisih
    if hasil.date() < hari:
        return time.min
    if hasil.date() > hari:
        return time.max
    return hasil.time()


class EventService:
    def __init__(self, repo, kalkulator=None):
        self.repo = repo  # dependency injection
        self.kalkulator = kalkulator or JavaPriceCalculator()

    def _check_name(self, nama):
        if len(nama.strip()) < 3:
            raise InvalidEventError("Nama acara minimal 3 karakter")

    def _check_schedule(self, data, kecuali_id=None):
        if data["tanggal"] < date.today():
            raise InvalidEventError("Tanggal acara minimal hari ini")
        mulai, selesai = data["jam_mulai"], data["jam_selesai"]
        if selesai <= mulai:
            raise InvalidEventError("Jam selesai harus setelah jam mulai")
        lain = self.repo.find_conflict(
            data["tanggal"], geser(mulai, -JEDA), geser(selesai, JEDA), kecuali_id
        )
        if lain is not None:
            raise ScheduleConflictError(
                f"Jadwal bentrok dengan {lain.nama} "
                f"({lain.jam_mulai:%H:%M}-{lain.jam_selesai:%H:%M}). "
                "Harus ada jeda minimal 1 jam."
            )

    def get_event(self, event_id):
        event = self.repo.get_event(event_id)
        if event is None:
            raise NotFoundError("Acara tidak ditemukan")
        return event

    def list_events(self):
        return self.repo.list_events()

    def list_tickets(self, event_id):
        self.get_event(event_id)
        return self.repo.list_tickets(event_id)

    def create_event(self, data: dict):
        self._check_name(data["nama"])
        self._check_schedule(data)
        event = self.repo.add(Event(**data))
        self.repo.log(f"Acara dibuat: {event.nama}")
        self.repo.commit()
        return event

    def update_event(self, event_id, data: dict):
        self._check_name(data["nama"])
        event = self.get_event(event_id)
        self._check_schedule(data, kecuali_id=event_id)
        for key, value in data.items():
            setattr(event, key, value)
        self.repo.log(f"Acara diubah: {event.nama}")
        self.repo.commit()
        return event

    def delete_event(self, event_id):
        event = self.get_event(event_id)
        if self.repo.event_has_registrations(event_id):
            raise EventInUseError("Acara sudah memiliki pendaftar, tidak bisa dihapus")
        self.repo.log(f"Acara dihapus: {event.nama}")
        self.repo.delete_event(event)
        self.repo.commit()

    def add_ticket(self, event_id, data: dict):
        self.get_event(event_id)
        ticket = self.repo.add(TicketType(event_id=event_id, **data))
        self.repo.log(f"Tiket ditambahkan: {ticket.nama}")
        self.repo.commit()
        return ticket

    def register(self, ticket_type_id, nama, email, no_hp, kategori="umum"):
        ticket = self.repo.get_ticket(ticket_type_id)
        if ticket is None:
            raise NotFoundError("Jenis tiket tidak ditemukan")

        email = email.lower()
        participant = self.repo.get_participant_by_email(email)
        if participant is None:
            participant = self.repo.add(Participant(nama=nama, email=email, no_hp=no_hp))
        elif self.repo.is_registered(participant.id, ticket.event_id):
            raise DuplicateRegistrationError("Email ini sudah terdaftar di acara tersebut")

        harga_akhir = self.kalkulator.hitung(kategori, ticket.harga)

        # Jika gagal, session ditutup tanpa commit sehingga semuanya dibatalkan
        if not self.repo.take_quota(ticket_type_id):
            raise QuotaExceededError("Kuota tiket sudah habis")

        registration = self.repo.add(
            Registration(
                participant_id=participant.id,
                ticket_type_id=ticket_type_id,
                token=str(uuid.uuid4()),
                harga_akhir=harga_akhir,
            )
        )
        self.repo.log(f"Registrasi baru: {participant.nama} ({kategori}, Rp{harga_akhir})")
        self.repo.commit()
        return registration

    def cancel_registration(self, token):
        registration = self.repo.get_registration(token)
        if registration is None or not self.repo.cancel(token):
            raise NotFoundError("Registrasi aktif tidak ditemukan")
        self.repo.return_quota(registration.ticket_type_id)
        self.repo.log(f"Registrasi dibatalkan: {token[:8]}")
        self.repo.commit()

    def list_registrations(self):
        return [
            {
                "token": r.token,
                "status": r.status,
                "harga_akhir": r.harga_akhir,
                "nama": p.nama,
                "email": p.email,
                "acara": e.nama,
                "tiket": t.nama,
            }
            for r, p, t, e in self.repo.list_registrations()
        ]

    def check_in(self, token):
        token = token.strip()
        if self.repo.get_registration(token) is None:
            raise NotFoundError("Token tidak ditemukan")
        if not self.repo.check_in(token):
            raise CheckInError("Token sudah dipakai atau registrasi dibatalkan")
        self.repo.log(f"Check-in: {token[:8]}")
        self.repo.commit()

    def list_activities(self):
        return [
            {"waktu": a.waktu.strftime("%d-%m-%Y %H:%M:%S"), "pesan": a.pesan}
            for a in self.repo.list_activities()
        ]

    def report(self):
        data = self.repo.list_registrations()
        hasil = []
        for event in self.repo.list_events():
            milik = [r for r, _, _, e in data if e.id == event.id]
            aktif = [r for r in milik if r.status != "batal"]
            hasil.append(
                {
                    "acara": event.nama,
                    "peserta": len(aktif),
                    "hadir": sum(r.status == "hadir" for r in milik),
                    "batal": len(milik) - len(aktif),
                    "pendapatan": sum(r.harga_akhir for r in aktif),
                    "sisa_kuota": sum(t.sisa_kuota for t in self.repo.list_tickets(event.id)),
                }
            )
        return hasil

    def dashboard(self):
        laporan = self.report()
        kunci = ["peserta", "hadir", "pendapatan", "sisa_kuota"]
        return {"acara": len(laporan), **{k: sum(x[k] for x in laporan) for k in kunci}}
