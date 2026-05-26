from pydantic import BaseModel, EmailStr, Field

from app.modules.users.schemas import UserOut


class ClientCreate(BaseModel):
    name: str = Field(min_length=1)
    description: str = Field(min_length=1)
    email: EmailStr
    password: str = Field(min_length=6)


class ClientOut(BaseModel):
    id: int
    name: str
    description: str
    user: UserOut

    class Config:
        from_attributes = True
