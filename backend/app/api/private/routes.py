from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.modules.calendar import schemas as calendar_schemas
from app.modules.calendar import service as calendar_service
from app.modules.clients import schemas as client_schemas
from app.modules.clients import service as client_service

router = APIRouter()

@router.get("/dashboard")
def dashboard():
    return {
        "message": "Area privada",
        "cards": [
            {"label": "Clientes ativos", "value": 128},
            {"label": "Demandas em gestao", "value": 24},
            {"label": "Alertas administrativos", "value": 3},
        ],
    }

@router.get("/profile/{role}")
def profile(role: str):
    profiles = {
        "admin": {
            "title": "Perfil administrativo",
            "description": "Gestao de usuarios, permissoes, auditoria e parametros do sistema.",
        },
        "management": {
            "title": "Perfil gestao",
            "description": "Acompanhamento operacional, indicadores, tarefas e carteira de clientes.",
        },
        "client": {
            "title": "Perfil cliente",
            "description": "Visao simplificada de status, documentos, solicitacoes e comunicados.",
        },
    }

    return profiles.get(role, profiles["client"])

@router.post("/clients", response_model=client_schemas.ClientOut, status_code=201)
def create_client(payload: client_schemas.ClientCreate, db: Session = Depends(get_db)):
    client = client_service.create_client(db, payload)
    if not client:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Ja existe um usuario com este email.",
        )
    return client

@router.get("/clients", response_model=list[client_schemas.ClientOut])
def list_clients(db: Session = Depends(get_db)):
    return client_service.list_clients(db)

@router.get("/clients/by-user/{user_id}", response_model=client_schemas.ClientOut)
def get_client_by_user(user_id: int, db: Session = Depends(get_db)):
    client = client_service.get_client_by_user(db, user_id)
    if not client:
        raise HTTPException(status_code=404, detail="Cliente nao encontrado.")
    return client

@router.get(
    "/clients/{client_id}/events",
    response_model=list[calendar_schemas.EventOut],
)
def list_client_events(client_id: int, db: Session = Depends(get_db)):
    if not client_service.get_client(db, client_id):
        raise HTTPException(status_code=404, detail="Cliente nao encontrado.")
    return calendar_service.list_client_events(db, client_id)

@router.post(
    "/clients/{client_id}/events",
    response_model=calendar_schemas.EventOut,
    status_code=201,
)
def create_client_event(
    client_id: int,
    payload: calendar_schemas.EventCreate,
    db: Session = Depends(get_db),
):
    if not client_service.get_client(db, client_id):
        raise HTTPException(status_code=404, detail="Cliente nao encontrado.")
    return calendar_service.create_event(db, client_id, payload)

@router.put(
    "/events/{event_id}/approval",
    response_model=calendar_schemas.EventOut,
)
def approve_event(
    event_id: int,
    payload: calendar_schemas.EventApproval,
    db: Session = Depends(get_db),
):
    event = calendar_service.set_approval(db, event_id, payload.status)
    if not event:
        raise HTTPException(status_code=404, detail="Evento nao encontrado.")
    return event
