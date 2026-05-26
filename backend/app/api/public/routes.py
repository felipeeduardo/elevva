from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.modules.users import schemas, service

router = APIRouter()

@router.get("/")
def home():
    return {
        "message": "Elevva public API",
        "areas": ["public", "private", "admin", "management", "client"],
    }

@router.post("/auth/login", response_model=schemas.AuthResponse)
def login(credentials: schemas.LoginIn, db: Session = Depends(get_db)):
    user = service.authenticate_user(db, credentials.email, credentials.password)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciais invalidas",
        )

    return {
        "token": f"dev-token-{user.role}-{user.id}",
        "user": user,
    }
