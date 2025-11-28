import tkinter as tk
from tkinter import messagebox
from database import SessionLocal
from Student import Student
from admin import Admin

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

        tk.Button(self.root, text="Login", width=15, command=self.check_login)\
            .pack(pady=20)

        self.root.mainloop()

    def check_login(self):
        user_id = self.id_entry.get()
        password = self.pass_entry.get()

        if user_id == "" or password == "":
            self.msg.config(text="Please fill everything")
            return

        if not user_id.isdigit() or len(user_id) != 10:
            self.msg.config(text="ID must be 10 numbers")
            return

        db = SessionLocal()

        # check student
        stu = db.query(Student).filter(
            Student.wallet_number == user_id,
            Student.password == password
        ).first()

        if stu:
            messagebox.showinfo("Done", f"Welcome {stu.first_name}")
            self.open_student(stu)
            db.close()
            return

        # check admin
        adm = db.query(Admin).filter(
            Admin.admin_id == int(user_id),
            Admin.password == password
        ).first()

        if adm:
            messagebox.showinfo("Done", f"Welcome {adm.name}")
            self.open_admin(adm)
            db.close()
            return

        self.msg.config(text="Wrong ID or password")
        db.close()

    def open_student(self, stu):
        w = tk.Toplevel(self.root)
        w.title("Student Page")
        w.geometry("300x200")
        tk.Label(w, text=f"Student: {stu.first_name} {stu.last_name}").pack(pady=20)

    def open_admin(self, adm):
        w = tk.Toplevel(self.root)
        w.title("Admin Page")
        w.geometry("300x200")
        tk.Label(w, text=f"Admin: {adm.name}").pack(pady=20)


if __name__ == "__main__":
    Login_window(root)
