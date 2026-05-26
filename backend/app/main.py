from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.public.routes import router as public_router
from app.api.private.routes import router as private_router
from app.api.admin.routes import router as admin_router
from app.db.base import Base
from app.db.session import SessionLocal, engine
from app.modules.calendar import models as calendar_models
from app.modules.clients import models as client_models
from app.modules.clients.service import seed_demo_client
from app.modules.users.service import seed_default_users

app = FastAPI(title="Elevva API")

# create tables (dev only)
Base.metadata.create_all(bind=engine)

with SessionLocal() as db:
    seed_default_users(db)
    seed_demo_client(db)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(public_router, prefix="/public")
app.include_router(private_router, prefix="/private")
app.include_router(admin_router, prefix="/admin")
