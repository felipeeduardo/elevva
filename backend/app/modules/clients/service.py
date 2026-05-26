from sqlalchemy.orm import Session

from app.modules.clients import models, schemas
from app.modules.users import schemas as user_schemas
from app.modules.users import service as user_service


def create_client(db: Session, payload: schemas.ClientCreate):
    if user_service.get_user_by_email(db, payload.email):
        return None

    user = user_service.create_user(
        db,
        user_schemas.UserCreate(
            name=payload.name,
            email=payload.email,
            password=payload.password,
            role="client",
        ),
    )
    client = models.Client(
        name=payload.name,
        description=payload.description,
        user_id=user.id,
    )
    db.add(client)
    db.commit()
    db.refresh(client)
    return client


def list_clients(db: Session):
    return db.query(models.Client).order_by(models.Client.name).all()


def get_client(db: Session, client_id: int):
    return db.query(models.Client).filter(models.Client.id == client_id).first()


def get_client_by_user(db: Session, user_id: int):
    return db.query(models.Client).filter(models.Client.user_id == user_id).first()


def seed_demo_client(db: Session):
    user = user_service.get_user_by_email(db, "cliente@elevva.com")
    if not user or get_client_by_user(db, user.id):
        return

    db.add(
        models.Client(
            name="Cliente Elevva",
            description="Conta demonstrativa para revisao do calendario editorial.",
            user_id=user.id,
        )
    )
    db.commit()
