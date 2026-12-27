from datetime import date, datetime, time

from sqlalchemy import CheckConstraint, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column

from data_access.database import Base


class Event(Base):
    __tablename__ = "events"
    id: Mapped[int] = mapped_column(primary_key=True)
    nama: Mapped[str] = mapped_column(String(150))
    deskripsi: Mapped[str] = mapped_column(String(1000), default="")
    lokasi: Mapped[str] = mapped_column(String(150))
    tanggal: Mapped[date]
    jam_mulai: Mapped[time | None]
    jam_selesai: Mapped[time | None]


class TicketType(Base):
    __tablename__ = "ticket_types"
    __table_args__ = (CheckConstraint("sisa_kuota >= 0", name="kuota_tidak_minus"),)
    id: Mapped[int] = mapped_column(primary_key=True)
    event_id: Mapped[int] = mapped_column(ForeignKey("events.id"))
    nama: Mapped[str] = mapped_column(String(100))
    harga: Mapped[int]
    sisa_kuota: Mapped[int]


class Participant(Base):
    __tablename__ = "participants"
    id: Mapped[int] = mapped_column(primary_key=True)
    nama: Mapped[str] = mapped_column(String(100))
    email: Mapped[str] = mapped_column(String(150), unique=True)
    no_hp: Mapped[str] = mapped_column(String(15))


class Registration(Base):
    __tablename__ = "registrations"
    id: Mapped[int] = mapped_column(primary_key=True)
    participant_id: Mapped[int] = mapped_column(ForeignKey("participants.id"))
    ticket_type_id: Mapped[int] = mapped_column(ForeignKey("ticket_types.id"))
    token: Mapped[str] = mapped_column(String(36), unique=True)
    status: Mapped[str] = mapped_column(String(20), default="terdaftar")
    harga_akhir: Mapped[int]


class ActivityLog(Base):
    __tablename__ = "activity_logs"
    id: Mapped[int] = mapped_column(primary_key=True)
    waktu: Mapped[datetime] = mapped_column(default=datetime.now)
    pesan: Mapped[str] = mapped_column(String(300))
