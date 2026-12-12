from sqlalchemy import Column, Integer, String, DateTime, Numeric, ForeignKey, func
from app.database import Base


class Booking(Base):
    __tablename__="bookings"
    
    id = Column(Integer, primary_key=True)
    user_id=Column(Integer,ForeignKey("users.id"),nullable=False)
    event_id=Column(Integer,ForeignKey("events.id"),nullable=False)
    quantity=Column(Integer,nullable=False)
    total_amount=Column(Numeric(10,2),nullable=False)
    status=Column(String,nullable=False,default="PENDING")
    created_at=Column(DateTime,server_default=func.now())
   