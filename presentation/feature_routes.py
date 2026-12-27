import csv
import io

from fastapi import APIRouter, Depends, Response
from fastapi.responses import FileResponse

from business_logic.service import EventService
from presentation.routes import get_service

router = APIRouter()


@router.post("/api/registrations/{token}/checkin")
def check_in(token: str, service: EventService = Depends(get_service)):
    service.check_in(token)
    return {"pesan": "Check-in berhasil"}


@router.get("/api/dashboard")
def dashboard(service: EventService = Depends(get_service)):
    return service.dashboard()


@router.get("/api/reports")
def report(service: EventService = Depends(get_service)):
    return service.report()


@router.get("/api/activities")
def activities(service: EventService = Depends(get_service)):
    return service.list_activities()


def aman(nilai):
    # Cegah teks dijalankan sebagai rumus saat CSV dibuka di Excel
    teks = str(nilai)
    return "'" + teks if teks.startswith(("=", "+", "-", "@")) else teks


@router.get("/api/reports/csv")
def report_csv(service: EventService = Depends(get_service)):
    kolom = ["acara", "peserta", "hadir", "batal", "pendapatan", "sisa_kuota"]
    buffer = io.StringIO()
    writer = csv.writer(buffer)
    writer.writerow(kolom)
    for baris in service.report():
        writer.writerow([aman(baris[k]) for k in kolom])
    return Response(
        buffer.getvalue(),
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=laporan.csv"},
    )


HALAMAN = {
    "/": "dashboard",
    "/acara": "acara",
    "/detail": "detail",
    "/registrasi": "registrasi",
    "/laporan": "laporan",
    "/riwayat": "riwayat",
}


def buat_halaman(berkas):
    def tampilkan():
        return FileResponse(f"static/{berkas}.html")

    return tampilkan


for alamat, berkas in HALAMAN.items():
    router.add_api_route(alamat, buat_halaman(berkas), include_in_schema=False)
