import tkinter
from tkinter import messagebox
import random
from database import SessionLocal
from Student import Student
from wallet import Wallet
from login import Login_window
from student_wallet import StudentWalletWindow


class signup:
    def __init__(self):
        self.main_window = tkinter.Tk()
        self.firstframe = tkinter.Frame(self.main_window)
        self.lastframe = tkinter.Frame(self.main_window)
        self.idframe = tkinter.Frame(self.main_window)
        self.passwordframe = tkinter.Frame(self.main_window)
        self.emailframe = tkinter.Frame(self.main_window)
        self.phoneframe = tkinter.Frame(self.main_window)
        self.buttonframe = tkinter.Frame(self.main_window)


        self.promptFirst = tkinter.Label(self.firstframe, text = "First Name: ")
        self.first_entry = tkinter.Entry(self.firstframe, width = 30)
        self.promptFirst.pack(side='left', padx=19, pady=5)
        self.first_entry.pack(side='left', padx=5, pady=5)

        self.promptLast = tkinter.Label(self.lastframe, text = "Last Name: ")
        self.last_entry = tkinter.Entry(self.lastframe, width = 30)
        self.promptLast.pack(side='left', padx=19, pady=5)
        self.last_entry.pack(side='left', padx=5, pady=5)

        self.promptId = tkinter.Label(self.idframe, text = "Student ID: ")
        self.id_entry = tkinter.Entry(self.idframe, width = 30)
        self.promptId.pack(side='left', padx=19, pady=5)
        self.id_entry.pack(side='left', padx=5, pady=5)

        self.promptPass = tkinter.Label(self.passwordframe, text = "Password: ")
        self.pass_entry = tkinter.Entry(self.passwordframe, width = 30)
        self.promptPass.pack(side='left', padx=21, pady=5)
        self.pass_entry.pack(side='left', padx=5, pady=5)

        self.promptEmail = tkinter.Label(self.emailframe, text = "Email: ")
        self.email_entry = tkinter.Entry(self.emailframe, width = 30)
        self.promptEmail.pack(side='left', padx=31, pady=5)
        self.email_entry.pack(side='left', padx=5, pady=5)

        self.promptPhone = tkinter.Label(self.phoneframe, text = "Phone Number: ")
        self.phone_entry = tkinter.Entry(self.phoneframe, width = 30)
        self.promptPhone.pack(side='left', padx=5, pady=5)
        self.phone_entry.pack(side='left', padx=5, pady=5)

        self.submit_button = tkinter.Button(
            self.buttonframe,
            text="Submit",
            command=self.submit_data, # Calls the function when clicked
            width=10,
            bg="green",
            fg="white"
        )
        self.submit_button.pack(side ='left',padx = 10, pady=10)

        self.login_button = tkinter.Button(
            self.buttonframe,
            text = 'Login',
            width = 10,
            bg = 'blue',
            fg = 'white',
            command = self.login
        )
        self.login_button.pack(side ='right',padx = 10, pady=10)



        #frame packing
        self.firstframe.pack()
        self.lastframe.pack()
        self.idframe.pack()
        self.passwordframe.pack()
        self.emailframe.pack()
        self.lastframe.pack()
        self.phoneframe.pack()
        self.buttonframe.pack()


        tkinter.mainloop()
    def login(self):
        self.main_window.destroy()
        Login_window()
    def generate_unique_wallet(self, session):
        while True:
            num = "".join(str(random.randint(0, 9)) for _ in range(10))
            exists = session.query(Wallet).filter_by(wallet_number=num).first()
            if not exists:
                return num

    def submit_data(self):
        submit = True
        first = self.first_entry.get()
        if first=='':
            tkinter.messagebox.showinfo('Error', 'First name cannot be empty')
            submit = False
        last = self.last_entry.get()
        if last=='':
            tkinter.messagebox.showinfo('Error', 'Last name cannot be empty')
            submit = False
        id = self.id_entry.get()
        if len(id) != 10 or not id.isdigit():
            tkinter.messagebox.showinfo('Error', 'Student ID must be 10 digits')
            submit = False
        db = SessionLocal()
        stu = db.query(Student).filter_by(student_id=id).first()
        if stu:
            tkinter.messagebox.showinfo('Error', 'Account with this ID already exists')
            submit = False

        password = self.pass_entry.get()
        if len(password) <6 or not password.isalnum():
            tkinter.messagebox.showinfo('Error', 'Password must be atleast 6 digits or letters')
            submit = False

        email = self.email_entry.get()
        if not email.endswith(r'@student.ksu.edu.sa'):
            tkinter.messagebox.showinfo('Error', 'Email must follow the format\n xxxxxxxx@student.ksu.edu.sa')
            submit = False


        phone = self.phone_entry.get()
        if len(phone) != 10 or not phone.isdigit() or not phone.startswith(r'05'):
            tkinter.messagebox.showinfo('Error', 'Phone number must be ten digits\n and follows the format 05XXXXXXXX')
            submit = False

        if submit:
            db = SessionLocal()
            wallet_num = self.generate_unique_wallet(db)
            wallet = Wallet(wallet_num, "student")  # creates a new instance of wallet for this student
            db.add(wallet)  # stores the wallet int he database
            student = Student(student_id=id, first_name=first, last_name=last, email=email, phone_num=phone,
                              password=password, wallet_number=wallet_num)
            db.add(student)
            db.commit()
            db.close()

            self.main_window.destroy()
            import tkinter as tk
            root = tk.Tk()
            StudentWalletWindow(root,student_id=id)
            root.mainloop()



