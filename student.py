from sqlalchemy import Column, Integer, String
from database import Base

class Student(Base):
        __tablename__ = "students"

        student_id = Column(Integer, primary_key=True)
        first_name = Column(String, unique=False, nullable=False)
        last_name = Column(String, unique=False, nullable=False)
        password = Column(String, unique=False, nullable=False)
        email = Column(String, unique=True, nullable=False)
        phone_num = Column(Integer, unique=True, nullable=False)
        wallet_number = Column(String, unique=True, nullable=False)

        def __init__(self, student_id, first_name, last_name, password, email, phone_num, wallet_number):
                self.student_id = student_id
                self.first_name = first_name
                self.last_name = last_name
                self.password = password
                self.email = email
                self.phone_num = phone_num
                self.wallet_number = wallet_number



