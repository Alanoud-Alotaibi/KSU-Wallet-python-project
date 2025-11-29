from sqlalchemy import Column, String
from database import Base

class Student(Base):
    __tablename__ = "students"

    student_id = Column(String(10), primary_key=True)
    first_name = Column(String, nullable=False)
    last_name = Column(String, nullable=False)
    password = Column(String, nullable=False)
    email = Column(String, nullable=False)
    phone_num = Column(String(10), nullable=False)
    wallet_number = Column(String, unique=True, nullable=False)

