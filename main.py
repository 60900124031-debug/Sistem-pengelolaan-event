from fastapi import FastAPI, HTTPException, Request

import config  # memastikan .env terbaca
from audit_log.interfaces import LogEntry
from audit_log.tracker import MemoryLogTracker

app = FastAPI(title="GelarAcara")
tracker = MemoryLogTracker()


@app.middleware("http")
async def audit_middleware(request: Request, call_next):
    status_code = 500
    try:
        response = await call_next(request)
        status_code = response.status_code
        return response
    finally:
        tracker.record_log(
            LogEntry(request.client.host, request.url.path, status_code)
        )


@app.get("/")
def home():
    return {"pesan": "GelarAcara berjalan"}


@app.get("/test-error")
def test_error():
    raise HTTPException(status_code=500, detail="Simulasi kesalahan server")


@app.get("/api/logs/stats")
def log_stats():
    return tracker.get_summary()