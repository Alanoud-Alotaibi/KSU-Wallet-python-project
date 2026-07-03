import tkinter as tk
from tkinter import messagebox
from database import SessionLocal
from student import Student
from admin import Admin
from admin_window import AdminWindow

class Login_window:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("KSU Wallet - Login")
        self.root.geometry("400x520")
        self.root.configure(bg="#F4F6F9")

        # Bind closing event to release db connection
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)

        # Header Title
        title_label = tk.Label(
            self.root, 
            text="KSU WALLET", 
            font=("Segoe UI", 24, "bold"), 
            fg="#006633", 
            bg="#F4F6F9"
        )
        title_label.pack(pady=(35, 10))

        subtitle_label = tk.Label(
            self.root, 
            text="Please log in to your account", 
            font=("Segoe UI", 10), 
            fg="#666666", 
            bg="#F4F6F9"
        )
        subtitle_label.pack(pady=(0, 20))

        # Card container for fields
        card_frame = tk.Frame(self.root, bg="#FFFFFF", padx=25, pady=25, bd=1, relief="solid", highlightthickness=0)
        card_frame.config(highlightbackground="#E0E0E0", highlightcolor="#E0E0E0")
        # In Tkinter, flat border style can be simulated
        card_frame.pack(pady=10, padx=30, fill="both", expand=True)

        # ID field
        id_label = tk.Label(card_frame, text="Student or Admin ID", font=("Segoe UI", 10, "bold"), fg="#333333", bg="#FFFFFF")
        id_label.pack(anchor="w", pady=(0, 5))
        
        self.id_entry = tk.Entry(card_frame, font=("Segoe UI", 11), bg="#F0F2F5", bd=0, relief="flat", insertbackground="black")
        self.id_entry.pack(fill="x", ipady=8, pady=(0, 15))

        # Password field
        pass_label = tk.Label(card_frame, text="Password", font=("Segoe UI", 10, "bold"), fg="#333333", bg="#FFFFFF")
        pass_label.pack(anchor="w", pady=(0, 5))
        
        self.pass_entry = tk.Entry(card_frame, font=("Segoe UI", 11), bg="#F0F2F5", bd=0, relief="flat", show="*", insertbackground="black")
        self.pass_entry.pack(fill="x", ipady=8, pady=(0, 10))

        # Message error label
        self.msg = tk.Label(card_frame, text="", font=("Segoe UI", 9), fg="#D32F2F", bg="#FFFFFF")
        self.msg.pack(pady=(5, 5))

        # Login Button
        self.login_btn = tk.Button(
            card_frame, 
            text="Login", 
            font=("Segoe UI", 11, "bold"), 
            bg="#006633", 
            fg="white", 
            bd=0, 
            relief="flat", 
            activebackground="#004d26", 
            activeforeground="white",
            command=self.check_login
        )
        self.login_btn.pack(fill="x", ipady=8, pady=(10, 5))
        self.login_btn.bind("<Enter>", lambda e: self.login_btn.config(bg="#004d26"))
        self.login_btn.bind("<Leave>", lambda e: self.login_btn.config(bg="#006633"))

        # Go to Sign Up Button
        self.signup_btn = tk.Button(
            card_frame, 
            text="Create New Account", 
            font=("Segoe UI", 10, "bold"), 
            bg="#1A5276", 
            fg="white", 
            bd=0, 
            relief="flat", 
            activebackground="#154360", 
            activeforeground="white",
            command=self.go_to_signup
        )
        self.signup_btn.pack(fill="x", ipady=8, pady=5)
        self.signup_btn.bind("<Enter>", lambda e: self.signup_btn.config(bg="#154360"))
        self.signup_btn.bind("<Leave>", lambda e: self.signup_btn.config(bg="#1A5276"))

        self.root.mainloop()

    def check_login(self):
        user_id = self.id_entry.get().strip()
        password = self.pass_entry.get().strip()

        if not user_id or not password:
            self.msg.config(text="Please fill in all fields")
            return

        if not user_id.isdigit() or len(user_id) != 10:
            self.msg.config(text="ID must be exactly 10 digits")
            return

        db = SessionLocal()
        try:
            # Check student login
            stu = db.query(Student).filter_by(student_id=user_id, password=password).first()
            if stu:
                messagebox.showinfo("Login Success", f"Welcome {stu.first_name}!")
                self.open_student(stu)
                return

            # Check admin login
            adm = db.query(Admin).filter_by(admin_id=user_id, password=password).first()
            if adm:
                messagebox.showinfo("Login Success", f"Welcome Admin {adm.admin_id}!")
                self.open_admin(adm)
                return

            self.msg.config(text="Invalid ID or password")
        finally:
            db.close()

    def open_student(self, stu):
        self.root.destroy()
        import tkinter as tk
        from student_wallet_window import StudentWalletWindow
        root = tk.Tk()
        StudentWalletWindow(root, student_id=stu.student_id)
        root.mainloop()

    def open_admin(self, adm):
        self.root.destroy()
        AdminWindow()

    def go_to_signup(self):
        self.root.destroy()
        from signup_window import signup
        signup()

    def on_close(self):
        self.root.destroy()


if __name__ == "__main__":
    Login_window()
