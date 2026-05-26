from datetime import date
from typing import Literal

from pydantic import BaseModel, Field

EventStatus = Literal["pending", "approved", "rejected"]


class EventCreate(BaseModel):
    scheduled_date: date
    title: str = Field(min_length=1)
    description: str = ""


class EventApproval(BaseModel):
    status: Literal["approved", "rejected"]


class EventOut(BaseModel):
    id: int
    client_id: int
    scheduled_date: date
    title: str
    description: str
    status: EventStatus

    class Config:
        from_attributes = True
