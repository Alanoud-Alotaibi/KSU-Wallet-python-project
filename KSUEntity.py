from sqlalchemy import Column, Integer, String, DateTime, Float
from datetime import datetime
from database import Base

class KSUEntity(Base):
        __tablename__ = "entities"

        id = Column(Integer, primary_key=True)
        name = Column(String, unique=False, nullable=False)
        wallet_number = Column(String, unique=True, nullable=False)
        wallet_type = Column(String, default="KSU")
        balance = Column(Float, default=0.0)
        created_date = Column(DateTime,default=datetime.now)