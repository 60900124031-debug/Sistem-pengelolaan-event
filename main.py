import asyncio
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles

from audit_log.interfaces import LogEntry
from audit_log.tracker import MemoryLogTracker
from business_logic.exceptions import DomainError
from data_access import models  # noqa: F401  (mendaftarkan tabel)
from data_access.database import Base, engine
from presentation.evaluator_routes import router as evaluator_router
from presentation.feature_routes import router as feature_router
from presentation.monitoring_routes import manager
from presentation.monitoring_routes import router as monitoring_router
from presentation.page_routes import router as page_router
from presentation.routes import router
from realtime.push import server_push


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(engine)
    tugas_push = asyncio.create_task(server_push(manager))
    yield
    tugas_push.cancel()


app = FastAPI(title="GelarAcara", lifespan=lifespan)
app.include_router(router)
app.include_router(evaluator_router)
app.include_router(monitoring_router)
app.include_router(page_router)
app.include_router(feature_router)
app.mount("/static", StaticFiles(directory="static"), name="static")
tracker = MemoryLogTracker()


@app.exception_handler(DomainError)
def handle_domain_error(request: Request, error: DomainError):
    return JSONResponse(
        status_code=error.status_code,
        content={"error": type(error).__name__, "pesan": str(error)},
    )


@app.middleware("http")
async def audit_middleware(request: Request, call_next):
    status_code = 500
    try:
        response = await call_next(request)
        status_code = response.status_code
        return response
    finally:
        tracker.record_log(LogEntry(request.client.host, request.url.path, status_code))


@app.get("/test-error")
def test_error():
    raise HTTPException(status_code=500, detail="Simulasi kesalahan server")


@app.get("/api/logs/stats")
def log_stats():
    return tracker.get_summary()
