import tkinter
from tkinter import messagebox
import random
from database import SessionLocal
from student import Student
from wallet import Wallet
from login import Login_window
from student_wallet import StudentWalletWindow


class signup:
    def __init__(self):
        self.main_window = tkinter.Tk()
        self.main_window.title("KSU Wallet - Sign Up")
        self.main_window.geometry("550x520")
        self.main_window.configure(bg="#F4F6F9")

        # Header Title
        title_label = tkinter.Label(
            self.main_window, 
            text="CREATE STUDENT ACCOUNT", 
            font=("Segoe UI", 16, "bold"), 
            fg="#006633", 
            bg="#F4F6F9"
        )
        title_label.pack(pady=(25, 5))

        subtitle_label = tkinter.Label(
            self.main_window, 
            text="Please fill in your details to register", 
            font=("Segoe UI", 10), 
            fg="#666666", 
            bg="#F4F6F9"
        )
        subtitle_label.pack(pady=(0, 15))

        # Card container for fields
        card_frame = tkinter.Frame(self.main_window, bg="#FFFFFF", padx=25, pady=25, bd=1, relief="solid", highlightthickness=0)
        card_frame.config(highlightbackground="#E0E0E0", highlightcolor="#E0E0E0")
        card_frame.pack(pady=10, padx=30, fill="both", expand=True)

        # 2-Column Grid Layout for Fields
        grid_frame = tkinter.Frame(card_frame, bg="#FFFFFF")
        grid_frame.pack(fill="both", expand=True)
        grid_frame.columnconfigure(0, weight=1)
        grid_frame.columnconfigure(1, weight=1)

        # Helper to style Entry fields
        def create_field(parent, label_text, row, col):
            lbl = tkinter.Label(parent, text=label_text, font=("Segoe UI", 9, "bold"), fg="#333333", bg="#FFFFFF")
            lbl.grid(row=row*2, column=col, sticky="w", padx=10, pady=(5, 2))
            
            entry = tkinter.Entry(parent, font=("Segoe UI", 10), bg="#F0F2F5", bd=0, relief="flat", insertbackground="black")
            entry.grid(row=row*2+1, column=col, sticky="we", padx=10, pady=(0, 10), ipady=6)
            return entry

        self.first_entry = create_field(grid_frame, "First Name", 0, 0)
        self.last_entry = create_field(grid_frame, "Last Name", 0, 1)
        self.id_entry = create_field(grid_frame, "Student ID (10 digits)", 1, 0)
        
        # Password entry needs show="*"
        lbl_pass = tkinter.Label(grid_frame, text="Password", font=("Segoe UI", 9, "bold"), fg="#333333", bg="#FFFFFF")
        lbl_pass.grid(row=4, column=1, sticky="w", padx=10, pady=(5, 2))
        self.pass_entry = tkinter.Entry(grid_frame, font=("Segoe UI", 10), bg="#F0F2F5", bd=0, relief="flat", show="*", insertbackground="black")
        self.pass_entry.grid(row=5, column=1, sticky="we", padx=10, pady=(0, 10), ipady=6)

        self.email_entry = create_field(grid_frame, "KSU Email", 3, 0)
        self.phone_entry = create_field(grid_frame, "Phone (05XXXXXXXX)", 3, 1)

        # Buttons frame
        btn_frame = tkinter.Frame(card_frame, bg="#FFFFFF")
        btn_frame.pack(fill="x", pady=(15, 0))
        btn_frame.columnconfigure(0, weight=1)
        btn_frame.columnconfigure(1, weight=1)

        # Submit button
        self.submit_button = tkinter.Button(
            btn_frame,
            text="Submit",
            font=("Segoe UI", 10, "bold"),
            bg="#006633",
            fg="white",
            bd=0,
            relief="flat",
            activebackground="#004d26",
            activeforeground="white",
            command=self.submit_data
        )
        self.submit_button.grid(row=0, column=0, padx=10, ipady=8, sticky="we")
        self.submit_button.bind("<Enter>", lambda e: self.submit_button.config(bg="#004d26"))
        self.submit_button.bind("<Leave>", lambda e: self.submit_button.config(bg="#006633"))

        # Login button
        self.login_button = tkinter.Button(
            btn_frame,
            text="Login Screen",
            font=("Segoe UI", 10, "bold"),
            bg="#1A5276",
            fg="white",
            bd=0,
            relief="flat",
            activebackground="#154360",
            activeforeground="white",
            command=self.login
        )
        self.login_button.grid(row=0, column=1, padx=10, ipady=8, sticky="we")
        self.login_button.bind("<Enter>", lambda e: self.login_button.config(bg="#154360"))
        self.login_button.bind("<Leave>", lambda e: self.login_button.config(bg="#1A5276"))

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
        first = self.first_entry.get().strip()
        if first=='':
            tkinter.messagebox.showinfo('Error', 'First name cannot be empty')
            submit = False
            return
        last = self.last_entry.get().strip()
        if last=='':
            tkinter.messagebox.showinfo('Error', 'Last name cannot be empty')
            submit = False
            return
        id = self.id_entry.get().strip()
        if len(id) != 10 or not id.isdigit():
            tkinter.messagebox.showinfo('Error', 'Student ID must be 10 digits')
            submit = False
            return

        password = self.pass_entry.get().strip()
        if len(password) <6 or not password.isalnum():
            tkinter.messagebox.showinfo('Error', 'Password must be atleast 6 digits or letters')
            submit = False
            return

        email = self.email_entry.get().strip()
        if not email.endswith('@student.ksu.edu.sa') or len(email) <= len('@student.ksu.edu.sa'):
            tkinter.messagebox.showinfo('Error', 'Email must follow the format\n xxxxxxxx@student.ksu.edu.sa')
            submit = False
            return

        phone = self.phone_entry.get().strip()
        if len(phone) != 10 or not phone.isdigit() or not phone.startswith('05'):
            tkinter.messagebox.showinfo('Error', 'Phone number must be ten digits\n and follows the format 05XXXXXXXX')
            submit = False
            return

        db = SessionLocal()
        try:
            stu = db.query(Student).filter_by(student_id=id).first()
            if stu:
                tkinter.messagebox.showinfo('Error', 'Account with this ID already exists')
                submit = False
                return

            if submit:
                wallet_num = self.generate_unique_wallet(db)
                wallet = Wallet(wallet_num, "student")  # creates a new instance of wallet for this student
                db.add(wallet)  # stores the wallet in the database

                student = Student(student_id=id, first_name=first, last_name=last, email=email, phone_num=phone,
                                  password=password, wallet_number=wallet_num)
                db.add(student)

                db.commit()

                self.main_window.destroy()
                import tkinter as tk
                root = tk.Tk()
                StudentWalletWindow(root, student_id=id)
                root.mainloop()
        finally:
            db.close()



