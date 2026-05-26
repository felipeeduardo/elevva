from typing import Literal

from pydantic import BaseModel, EmailStr

UserRole = Literal["admin", "management", "client"]

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str
    role: UserRole = "client"

class UserOut(BaseModel):
    id: int
    name: str
    email: EmailStr
    role: UserRole

    class Config:
        from_attributes = True

class LoginIn(BaseModel):
    email: EmailStr
    password: str

class AuthResponse(BaseModel):
    token: str
    user: UserOut

class PermissionOut(BaseModel):
    id: int
    code: str
    description: str

    class Config:
        from_attributes = True

class RoleOut(BaseModel):
    id: int
    name: UserRole
    description: str
    permissions: list[PermissionOut]

    class Config:
        from_attributes = True

class AssignRoleIn(BaseModel):
    role: UserRole
