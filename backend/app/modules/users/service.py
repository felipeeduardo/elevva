from sqlalchemy.orm import Session
from app.modules.users import models, schemas
from app.core.security import hash_password, verify_password

DEFAULT_USERS = [
    {
        "name": "Admin Elevva",
        "email": "admin@elevva.com",
        "password": "admin123",
        "role": "admin",
    },
    {
        "name": "Gestao Elevva",
        "email": "gestao@elevva.com",
        "password": "gestao123",
        "role": "management",
    },
    {
        "name": "Cliente Elevva",
        "email": "cliente@elevva.com",
        "password": "cliente123",
        "role": "client",
    },
]

DEFAULT_ROLES = [
    {
        "name": "admin",
        "description": "Administracao de acessos, configuracoes e auditoria.",
        "permissions": [
            ("users.read", "Visualizar usuarios."),
            ("users.write", "Criar e alterar usuarios."),
            ("roles.manage", "Gerenciar perfis e permissoes."),
            ("dashboard.read", "Visualizar indicadores gerais."),
        ],
    },
    {
        "name": "management",
        "description": "Gestao da operacao e acompanhamento de clientes.",
        "permissions": [
            ("users.read", "Visualizar usuarios."),
            ("dashboard.read", "Visualizar indicadores gerais."),
            ("clients.manage", "Gerenciar carteira de clientes."),
        ],
    },
    {
        "name": "client",
        "description": "Acesso do cliente aos seus dados e solicitacoes.",
        "permissions": [
            ("client.portal", "Acessar a area do cliente."),
        ],
    },
]

def create_user(db: Session, user: schemas.UserCreate):
    db_user = models.User(
        name=user.name,
        email=user.email,
        password=hash_password(user.password),
        role=user.role
    )
    role = get_role_by_name(db, user.role)
    if role:
        db_user.roles.append(role)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def list_users(db: Session):
    return db.query(models.User).all()

def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()

def authenticate_user(db: Session, email: str, password: str):
    user = get_user_by_email(db, email)
    if not user or not verify_password(password, user.password):
        return None
    return user

def get_role_by_name(db: Session, name: str):
    return db.query(models.Role).filter(models.Role.name == name).first()

def list_roles(db: Session):
    return db.query(models.Role).all()

def list_permissions(db: Session):
    return db.query(models.Permission).all()

def assign_role(db: Session, user_id: int, role_name: str):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    role = get_role_by_name(db, role_name)

    if not user or not role:
        return None

    user.role = role.name
    user.roles = [role]
    db.commit()
    db.refresh(user)
    return user

def seed_access_control(db: Session):
    permissions = {
        permission.code: permission
        for permission in db.query(models.Permission).all()
    }

    for role_data in DEFAULT_ROLES:
        role = get_role_by_name(db, role_data["name"])
        if not role:
            role = models.Role(
                name=role_data["name"],
                description=role_data["description"],
            )
            db.add(role)

        role.permissions = []
        for code, description in role_data["permissions"]:
            permission = permissions.get(code)
            if not permission:
                permission = models.Permission(code=code, description=description)
                db.add(permission)
                permissions[code] = permission
            role.permissions.append(permission)

    db.commit()

def seed_default_users(db: Session):
    seed_access_control(db)

    for user in DEFAULT_USERS:
        db_user = get_user_by_email(db, user["email"])
        if not db_user:
            create_user(db, schemas.UserCreate(**user))
            continue

        assign_role(db, db_user.id, user["role"])
