"""Menambah kolom jam ke tabel events yang sudah ada. Data lama tidak hilang."""
from sqlalchemy import text

from data_access.database import engine

with engine.begin() as conn:
    conn.execute(text("ALTER TABLE events ADD COLUMN IF NOT EXISTS jam_mulai TIME"))
    conn.execute(text("ALTER TABLE events ADD COLUMN IF NOT EXISTS jam_selesai TIME"))
print("Kolom jam_mulai dan jam_selesai siap")
