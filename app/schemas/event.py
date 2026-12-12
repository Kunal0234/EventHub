from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel, ConfigDict, Field


class EventCreate(BaseModel):
    title: str
    description: str
    venue: str
    category: str
    event_date: datetime
    price: Decimal = Field(ge=0)
    total_tickets: int = Field(gt=0)


class EventUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    venue: str | None = None
    category: str | None = None
    event_date: datetime | None = None
    price: Decimal | None = Field(default=None, ge=0)
    total_tickets: int | None = Field(default=None, gt=0)


class EventResponse(BaseModel):
    id: int
    title: str
    description: str
    venue: str
    category: str
    event_date: datetime
    price: Decimal
    total_tickets: int
    available_tickets: int
    organizer_id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
