from fastapi import APIRouter, Depends, Request
from fastapi.responses import FileResponse
from fastapi.templating import Jinja2Templates

from business_logic.service import EventService
from presentation.routes import get_service

router = APIRouter()
templates = Jinja2Templates(directory="templates")


def ambil_katalog(service: EventService):
    """Data yang sama dipakai CSR dan SSR agar perbandingannya adil."""
    return [
        {
            "nama": acara.nama,
            "lokasi": acara.lokasi,
            "tanggal": acara.tanggal.isoformat(),
            "jam": (
                f"{acara.jam_mulai:%H:%M}-{acara.jam_selesai:%H:%M}"
                if acara.jam_mulai and acara.jam_selesai
                else "jam belum diisi"
            ),
            "tiket": [
                {"nama": t.nama, "harga": t.harga, "sisa_kuota": t.sisa_kuota}
                for t in service.list_tickets(acara.id)
            ],
        }
        for acara in service.list_events()
    ]


@router.get("/api/catalog")
def catalog(service: EventService = Depends(get_service)):
    return ambil_katalog(service)


@router.get("/csr")
def csr_page():
    return FileResponse("static/csr.html")


@router.get("/ssr")
def ssr_page(request: Request, service: EventService = Depends(get_service)):
    return templates.TemplateResponse(request, "ssr.html", {"acara": ambil_katalog(service)})
