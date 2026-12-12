from sqlalchemy import Column,Integer,String,DateTime,func
from app.database import Base


class User(Base):
    __tablename__="users"
    # column_name = Column(DataType,primary_key=True)
    id = Column(Integer,primary_key=True)
    name=Column(String,nullable=False)
    email=Column(String,unique=True,nullable=False)
    hashed_password=Column(String,nullable=False)
    role=Column(String,nullable=False)
    created_at=Column(DateTime,server_default=func.now())
   