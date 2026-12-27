from datetime import datetime

from fastapi import WebSocket


class ConnectionManager:
    def __init__(self):
        self.clients: dict[WebSocket, str] = {}
        self._nomor = 0

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self._nomor += 1
        self.clients[websocket] = f"Pengguna-{self._nomor}"
        return self.clients[websocket]

    def disconnect(self, websocket: WebSocket):
        self.clients.pop(websocket, None)

    async def broadcast(self, tipe: str, **data):
        pesan = {"tipe": tipe, "waktu": datetime.now().strftime("%H:%M:%S"), **data}
        for client in list(self.clients):
            try:
                await client.send_json(pesan)
            except Exception:
                self.disconnect(client)

    async def broadcast_online(self):
        await self.broadcast("online", jumlah=len(self.clients))
