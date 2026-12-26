from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from business_logic.service import EventService
from data_access.database import get_db
from data_access.repository import EventRepository
from presentation.schemas import (
    EventIn,
    EventOut,
    RegistrationIn,
    RegistrationOut,
    TicketIn,
    TicketOut,
)

router = APIRouter(prefix="/api")


def get_service(db: Session = Depends(get_db)):
    return EventService(EventRepository(db))


@router.post("/events", status_code=201, response_model=EventOut)
def create_event(body: EventIn, service: EventService = Depends(get_service)):
    return service.create_event(body.model_dump())


@router.get("/events", response_model=list[EventOut])
def list_events(service: EventService = Depends(get_service)):
    return service.list_events()


@router.get("/events/{event_id}", response_model=EventOut)
def get_event(event_id: int, service: EventService = Depends(get_service)):
    return service.get_event(event_id)


@router.put("/events/{event_id}", response_model=EventOut)
def update_event(event_id: int, body: EventIn, service: EventService = Depends(get_service)):
    return service.update_event(event_id, body.model_dump())


@router.delete("/events/{event_id}", status_code=204)
def delete_event(event_id: int, service: EventService = Depends(get_service)):
    service.delete_event(event_id)


@router.post("/events/{event_id}/tickets", status_code=201, response_model=TicketOut)
def add_ticket(event_id: int, body: TicketIn, service: EventService = Depends(get_service)):
    return service.add_ticket(event_id, body.model_dump())


@router.get("/events/{event_id}/tickets", response_model=list[TicketOut])
def list_tickets(event_id: int, service: EventService = Depends(get_service)):
    return service.list_tickets(event_id)


@router.post("/registrations", status_code=201, response_model=RegistrationOut)
def register(body: RegistrationIn, service: EventService = Depends(get_service)):
    return service.register(**body.model_dump())


@router.get("/registrations")
def list_registrations(service: EventService = Depends(get_service)):
    return service.list_registrations()


@router.delete("/registrations/{token}", status_code=204)
def cancel_registration(token: str, service: EventService = Depends(get_service)):
    service.cancel_registration(token)
