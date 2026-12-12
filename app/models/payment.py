from sqlalchemy import Column, Integer, String, DateTime, Numeric, ForeignKey, func
from app.database import Base


class Payment(Base):
    __tablename__ = "payments"

    id = Column(Integer, primary_key=True)
    booking_id = Column(Integer,ForeignKey("bookings.id"),unique=True,nullable=False )
    amount = Column(Numeric(10, 2), nullable=False)
    status = Column(String, nullable=False, default="PENDING")
    created_at = Column(DateTime, server_default=func.now())