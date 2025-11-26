from sqlalchemy import Column, Integer, String
from database import Base

class Admin(Base):
    __tablename__ = "admins"

    # primary key
    admin_id = Column(Integer, primary_key=True)


    password = Column(String, nullable=False)


    name = Column(String, default="KSU Admin")




