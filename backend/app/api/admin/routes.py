from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.modules.users import service, schemas

router = APIRouter()

@router.post("/users", response_model=schemas.UserOut)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    return service.create_user(db, user)

@router.get("/users", response_model=list[schemas.UserOut])
def list_users(db: Session = Depends(get_db)):
    return service.list_users(db)

@router.get("/roles", response_model=list[schemas.RoleOut])
def list_roles(db: Session = Depends(get_db)):
    return service.list_roles(db)

@router.get("/permissions", response_model=list[schemas.PermissionOut])
def list_permissions(db: Session = Depends(get_db)):
    return service.list_permissions(db)

@router.put("/users/{user_id}/role", response_model=schemas.UserOut)
def assign_role(
    user_id: int,
    payload: schemas.AssignRoleIn,
    db: Session = Depends(get_db),
):
    user = service.assign_role(db, user_id, payload.role)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Usuario ou perfil nao encontrado.",
        )
    return user
