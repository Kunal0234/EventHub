from sqlalchemy import Column, Integer, String, DateTime, Text, Numeric, ForeignKey, func
from app.database import Base

class Event(Base):
    __tablename__="events"
    id= Column(Integer,primary_key=True)
    title= Column(String,nullable=False)
    description=Column(Text,nullable=False)
    venue=Column(String,nullable=False)
    category=Column(String,nullable=False)
    event_date = Column(DateTime,nullable=False)
    price=Column(Numeric(10,2),nullable=False)
    total_tickets=Column(Integer,nullable=False)
    available_tickets=Column(Integer,nullable=False)
    organizer_id = Column(Integer, ForeignKey("users.id"),nullable=False)
    created_at=Column(DateTime,server_default=func.now())
