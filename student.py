from sqlalchemy import Column, Integer, String
from database import Base

class Student(Base):
        __tablename__ = "students"

        id = Column(Integer, primary_key=True)
        first_name = Column(String, unique=False, nullable=False)
        last_name = Column(String, unique=False, nullable=False)
        password = Column(String, unique=False, nullable=False)
        email = Column(String, unique=True, nullable=False)
        phone_num = Column(Integer, unique=True, nullable=False)
        wallet_number = Column(String, unique=True, nullable=False)
        wallet_type = Column(String, default="Student")

