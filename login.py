import tkinter as tk
from tkinter import messagebox
from database import SessionLocal
from Student import Student
from admin import Admin
from admin_window import AdminWindow

class Login_window:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Login")
        self.root.geometry("350x500")

        tk.Label(self.root, text="Login Page", font=("Arial", 16)).pack(pady=20)

        frame = tk.Frame(self.root)
        frame.pack(pady=10)

        tk.Label(frame, text="ID:").grid(row=0, column=0, pady=5)
        self.id_entry = tk.Entry(frame, width=20)
        self.id_entry.grid(row=0, column=1, pady=5)

        tk.Label(frame, text="Password:").grid(row=1, column=0, pady=5)
        self.pass_entry = tk.Entry(frame, width=20, show="*")
        self.pass_entry.grid(row=1, column=1, pady=5)

        self.msg = tk.Label(self.root, text="", fg="red")
        self.msg.pack(pady=5)

        tk.Button(self.root, text="Login", width=15, command=self.check_login).pack(pady=20)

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

        # Check student login
        stu = db.query(Student).filter_by(student_id=user_id, password=password).first()
        if stu:
            messagebox.showinfo("Login Success", f"Welcome {stu.first_name}!")
            self.open_student(stu)
            db.close()
            return

        # Check admin login
        adm = db.query(Admin).filter_by(admin_id=user_id, password=password).first()
        if adm:
            messagebox.showinfo("Login Success", f"Welcome Admin {adm.admin_id}!")
            self.open_admin(adm)
            db.close()
            return

        self.msg.config(text="Invalid ID or password")
        db.close()

    def open_student(self, stu):

        self.root.destroy()
        import tkinter as tk
        from student_wallet import StudentWalletWindow
        root = tk.Tk()
        StudentWalletWindow(root, student_id=stu.student_id)
        root.mainloop()

    def open_admin(self, adm):
        self.root.destroy()
        AdminWindow()


if __name__ == "__main__":
    Login_window()
