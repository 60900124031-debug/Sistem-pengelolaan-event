import asyncio
import logging

from business_logic.service import EventService
from data_access.database import SessionLocal
from data_access.repository import EventRepository

INTERVAL_DETIK = 5


def ambil_kuota():
    with SessionLocal() as db:
        service = EventService(EventRepository(db))
        return [
            {"acara": acara.nama, "tiket": tiket.nama, "sisa_kuota": tiket.sisa_kuota}
            for acara in service.list_events()
            for tiket in service.list_tickets(acara.id)
        ]


async def server_push(manager):
    """Padanan setInterval di Python: kirim data setiap 5 detik."""
    while True:
        await asyncio.sleep(INTERVAL_DETIK)
        if not manager.clients:
            continue
        try:
            # Query database dijalankan di thread agar tidak menghambat WebSocket
            data = await asyncio.to_thread(ambil_kuota)
            await manager.broadcast("kuota", data=data)
        except Exception:
            logging.exception("Server push gagal")
