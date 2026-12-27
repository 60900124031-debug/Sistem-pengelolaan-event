from sqlalchemy import delete, select, update
from sqlalchemy.orm import Session

from data_access.models import ActivityLog, Event, Participant, Registration, TicketType


class EventRepository:
    """Hanya mengurus akses data. Commit dilakukan oleh service."""

    def __init__(self, db: Session):
        self.db = db

    def add(self, obj):
        self.db.add(obj)
        self.db.flush()
        return obj

    def commit(self):
        self.db.commit()

    def list_events(self):
        return self.db.scalars(select(Event).order_by(Event.id)).all()

    def find_conflict(self, tanggal, jam_mulai, jam_selesai, kecuali_id=None):
        # Dua jadwal bentrok jika masing-masing mulai sebelum yang lain selesai
        query = select(Event).where(
            Event.tanggal == tanggal,
            Event.jam_mulai < jam_selesai,
            Event.jam_selesai > jam_mulai,
        )
        if kecuali_id is not None:
            query = query.where(Event.id != kecuali_id)
        return self.db.scalars(query.limit(1)).first()

    def get_event(self, event_id):
        return self.db.get(Event, event_id)

    def list_tickets(self, event_id):
        query = select(TicketType).where(TicketType.event_id == event_id)
        return self.db.scalars(query.order_by(TicketType.id)).all()

    def get_ticket(self, ticket_id):
        return self.db.get(TicketType, ticket_id)

    def delete_event(self, event):
        tiket = select(TicketType.id).where(TicketType.event_id == event.id)
        self.db.execute(delete(Registration).where(Registration.ticket_type_id.in_(tiket)))
        self.db.execute(delete(TicketType).where(TicketType.event_id == event.id))
        self.db.delete(event)

    def event_has_registrations(self, event_id):
        # Hanya pendaftaran aktif (terdaftar atau hadir) yang mengunci acara
        query = (
            select(Registration.id)
            .join(TicketType)
            .where(TicketType.event_id == event_id, Registration.status != "batal")
        )
        return self.db.execute(query.limit(1)).first() is not None

    def get_participant_by_email(self, email):
        return self.db.scalar(select(Participant).where(Participant.email == email))

    def is_registered(self, participant_id, event_id):
        query = (
            select(Registration.id)
            .join(TicketType)
            .where(
                Registration.participant_id == participant_id,
                TicketType.event_id == event_id,
                Registration.status != "batal",
            )
        )
        return self.db.execute(query.limit(1)).first() is not None

    def take_quota(self, ticket_id):
        # Satu perintah UPDATE agar aman saat banyak orang mendaftar bersamaan
        query = (
            update(TicketType)
            .where(TicketType.id == ticket_id, TicketType.sisa_kuota > 0)
            .values(sisa_kuota=TicketType.sisa_kuota - 1)
        )
        return self.db.execute(query).rowcount == 1

    def return_quota(self, ticket_id):
        query = (
            update(TicketType)
            .where(TicketType.id == ticket_id)
            .values(sisa_kuota=TicketType.sisa_kuota + 1)
        )
        self.db.execute(query)

    def cancel(self, token):
        query = (
            update(Registration)
            .where(Registration.token == token, Registration.status != "batal")
            .values(status="batal")
        )
        return self.db.execute(query).rowcount == 1

    def get_registration(self, token):
        return self.db.scalar(select(Registration).where(Registration.token == token))

    def list_registrations(self):
        query = (
            select(Registration, Participant, TicketType, Event)
            .join(Participant, Registration.participant_id == Participant.id)
            .join(TicketType, Registration.ticket_type_id == TicketType.id)
            .join(Event, TicketType.event_id == Event.id)
            .order_by(Registration.id)
        )
        return self.db.execute(query).all()

    def log(self, pesan):
        self.db.add(ActivityLog(pesan=pesan[:300]))

    def list_activities(self, limit=100):
        query = select(ActivityLog).order_by(ActivityLog.id.desc()).limit(limit)
        return self.db.scalars(query).all()

    def check_in(self, token):
        query = (
            update(Registration)
            .where(Registration.token == token, Registration.status == "terdaftar")
            .values(status="hadir")
        )
        return self.db.execute(query).rowcount == 1
