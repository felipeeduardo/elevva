from sqlalchemy.orm import Session

from app.modules.calendar import models, schemas


def create_event(db: Session, client_id: int, payload: schemas.EventCreate):
    event = models.CalendarEvent(client_id=client_id, **payload.model_dump())
    db.add(event)
    db.commit()
    db.refresh(event)
    return event


def list_client_events(db: Session, client_id: int):
    return (
        db.query(models.CalendarEvent)
        .filter(models.CalendarEvent.client_id == client_id)
        .order_by(models.CalendarEvent.scheduled_date, models.CalendarEvent.id)
        .all()
    )


def set_approval(db: Session, event_id: int, status: str):
    event = (
        db.query(models.CalendarEvent)
        .filter(models.CalendarEvent.id == event_id)
        .first()
    )
    if not event:
        return None

    event.status = status
    db.commit()
    db.refresh(event)
    return event
