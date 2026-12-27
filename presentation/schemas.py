from datetime import date, time
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class EventIn(BaseModel):
    # Panjang minimal nama sengaja diperiksa di business logic
    nama: str = Field(max_length=150)
    deskripsi: str = Field(default="", max_length=1000)
    lokasi: str = Field(min_length=3, max_length=150)
    tanggal: date
    jam_mulai: time
    jam_selesai: time


class EventOut(EventIn):
    model_config = ConfigDict(from_attributes=True)
    id: int
    jam_mulai: time | None  # acara lama belum punya jam
    jam_selesai: time | None


class TicketIn(BaseModel):
    nama: str = Field(min_length=3, max_length=100)
    harga: int = Field(ge=0, le=100_000_000)
    sisa_kuota: int = Field(ge=1, le=100_000)


class TicketOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    event_id: int
    nama: str
    harga: int
    sisa_kuota: int


class RegistrationIn(BaseModel):
    ticket_type_id: int = Field(gt=0)
    nama: str = Field(min_length=3, max_length=100)
    email: str = Field(max_length=150, pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
    no_hp: str = Field(pattern=r"^08\d{8,11}$")
    kategori: Literal["umum", "mahasiswa", "earlybird"] = "umum"


class RegistrationOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    token: str
    status: str
    harga_akhir: int
