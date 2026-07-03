import tkinter as tk
from database import Base, engine, SessionLocal
from admin import Admin
from student import Student
from wallet import Wallet
from KSUEntity import KSUEntity
from signup_window import signup
from sqlalchemy import func
import random
def generate_wallet(session, wallet_type):
    while True:
        num = "".join(str(random.randint(0, 9)) for _ in range(10))
        if not session.query(Wallet).filter_by(wallet_number=num).first():
            break

    wallet = Wallet(wallet_number=num, wallet_type=wallet_type)
    session.add(wallet)
    return num
def initialize_database():
    Base.metadata.create_all(engine) #this creates all the tables
    session = SessionLocal()
    try:
        admin_count = session.query(func.count(Admin.admin_id)).scalar() #checks how many admins are in the system
        if admin_count == 0: #if there is no admin it creates one
            admin = Admin(admin_id="1234567890", password="admin123")
            session.add(admin)

        student_count = session.query(func.count(Student.student_id)).scalar() #checks how many student in the database
        if student_count < 2:
            wallet1 = generate_wallet(session, "student")
            s1 = Student(
                student_id="1234567890",
                first_name="Demo",
                last_name="User",
                email="demo@student.ksu.edu.sa",
                phone_num = "0555555555",
                password="student123",
                wallet_number=wallet1,
            )
            session.add(s1)

            wallet2 = generate_wallet(session, "student")
            s2 = Student(
                student_id="1111111111",
                first_name="Example",
                last_name="Person",
                email="example@student.ksu.edu.sa",
                phone_num = "0566666666",
                password="student123",
                wallet_number=wallet2,
            )
            session.add(s2)

        session.commit()
    finally:
        session.close()


def main():
    initialize_database() #creates the database before opening the window
    signup() #automaticzlly starts with the sign up window


if __name__ == "__main__": #this is where it starts to run the main class
    main()
