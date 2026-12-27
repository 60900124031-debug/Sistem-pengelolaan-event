from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from fastapi.responses import FileResponse

from realtime.manager import ConnectionManager

router = APIRouter()
manager = ConnectionManager()


@router.get("/monitoring")
def monitoring_page():
    return FileResponse("static/monitoring.html")


@router.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    nama = await manager.connect(websocket)
    try:
        await manager.broadcast_online()
        await manager.broadcast("pesan", pengirim="Server", isi=f"{nama} bergabung")
        while True:
            isi = (await websocket.receive_text()).strip()[:200]
            if isi:
                await manager.broadcast("pesan", pengirim=nama, isi=isi)
    except WebSocketDisconnect:
        pass
    finally:
        manager.disconnect(websocket)
        await manager.broadcast_online()
        await manager.broadcast("pesan", pengirim="Server", isi=f"{nama} keluar")
