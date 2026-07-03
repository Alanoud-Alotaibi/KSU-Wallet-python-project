# student_wallet_window.py
import tkinter as tk
from tkinter import messagebox

from database import SessionLocal
from student import Student
from wallet import Wallet
from KSUEntity import KSUEntity

class StudentWalletWindow:
    def __init__(self, master, student_id):
        self.master = master
        self.master.title("KSU Wallet - Student Portal")
        self.master.geometry("460x460")
        self.master.configure(bg="#F4F6F9")

        self.session = SessionLocal()
        self.student_id = student_id

        # Bind closing event to release db connection
        self.master.protocol("WM_DELETE_WINDOW", self.on_close)

        self.student = self.session.query(Student).filter_by(student_id=student_id).first()
        if not self.student:
            messagebox.showerror("Error", "Student not found.")
            self.session.close()
            master.destroy()
            return

        self.wallet = self.session.query(Wallet).filter_by(wallet_number=self.student.wallet_number).first()

        # Header Title
        title_label = tk.Label(
            self.master, 
            text="STUDENT WALLET PORTAL", 
            font=("Segoe UI", 14, "bold"), 
            fg="#006633", 
            bg="#F4F6F9"
        )
        title_label.pack(pady=(20, 10))

        # Main Card Frame
        card_frame = tk.Frame(self.master, bg="#FFFFFF", padx=20, pady=20, bd=1, relief="solid", highlightthickness=0)
        card_frame.config(highlightbackground="#E0E0E0", highlightcolor="#E0E0E0")
        card_frame.pack(pady=10, padx=25, fill="both", expand=True)

        # Balance dashboard section (large text)
        info_frame = tk.Frame(card_frame, bg="#FFFFFF")
        info_frame.pack(fill="x", pady=(0, 15))

        wallet_num_lbl = tk.Label(
            info_frame, 
            text=f"Wallet: {self.wallet.wallet_number}", 
            font=("Segoe UI", 10, "bold"), 
            fg="#666666", 
            bg="#FFFFFF"
        )
        wallet_num_lbl.pack(anchor="w")

        balance_title_lbl = tk.Label(
            info_frame, 
            text="Current Balance", 
            font=("Segoe UI", 9), 
            fg="#999999", 
            bg="#FFFFFF"
        )
        balance_title_lbl.pack(anchor="w", pady=(5, 0))

        self.balance_label = tk.Label(
            info_frame, 
            text=f"{self.wallet.balance:.2f} SR", 
            font=("Segoe UI", 22, "bold"), 
            fg="#006633", 
            bg="#FFFFFF"
        )
        self.balance_label.pack(anchor="w")

        # Separator line
        sep = tk.Frame(card_frame, height=1, bg="#E0E0E0")
        sep.pack(fill="x", pady=(0, 15))

        # Input fields
        tk.Label(card_frame, text="Target Wallet Number", font=("Segoe UI", 9, "bold"), fg="#333333", bg="#FFFFFF").pack(anchor="w", pady=(0, 3))
        self.target_entry = tk.Entry(card_frame, font=("Segoe UI", 10), bg="#F0F2F5", bd=0, relief="flat", insertbackground="black")
        self.target_entry.pack(fill="x", ipady=6, pady=(0, 10))

        tk.Label(card_frame, text="Amount (SR)", font=("Segoe UI", 9, "bold"), fg="#333333", bg="#FFFFFF").pack(anchor="w", pady=(0, 3))
        self.amount_entry = tk.Entry(card_frame, font=("Segoe UI", 10), bg="#F0F2F5", bd=0, relief="flat", insertbackground="black")
        self.amount_entry.pack(fill="x", ipady=6, pady=(0, 15))

        # Button container
        btn_frame = tk.Frame(card_frame, bg="#FFFFFF")
        btn_frame.pack(fill="x")
        btn_frame.columnconfigure(0, weight=1)
        btn_frame.columnconfigure(1, weight=1)

        # Pay Button
        self.pay_btn = tk.Button(
            btn_frame, 
            text="Pay Now", 
            font=("Segoe UI", 10, "bold"), 
            bg="#006633", 
            fg="white", 
            bd=0, 
            relief="flat",
            activebackground="#004d26",
            activeforeground="white",
            command=self.pay
        )
        self.pay_btn.grid(row=0, column=0, padx=(0, 8), ipady=8, sticky="we")
        self.pay_btn.bind("<Enter>", lambda e: self.pay_btn.config(bg="#004d26"))
        self.pay_btn.bind("<Leave>", lambda e: self.pay_btn.config(bg="#006633"))

        # Back Button
        self.back_btn = tk.Button(
            btn_frame, 
            text="Log Out", 
            font=("Segoe UI", 10, "bold"), 
            bg="#757575", 
            fg="white", 
            bd=0, 
            relief="flat",
            activebackground="#616161",
            activeforeground="white",
            command=self.back
        )
        self.back_btn.grid(row=0, column=1, padx=(8, 0), ipady=8, sticky="we")
        self.back_btn.bind("<Enter>", lambda e: self.back_btn.config(bg="#616161"))
        self.back_btn.bind("<Leave>", lambda e: self.back_btn.config(bg="#757575"))

    def refresh_balance(self):
        self.session.refresh(self.wallet)
        self.balance_label.config(text=f"{self.wallet.balance:.2f} SR")

    def pay(self):
        tnum = self.target_entry.get().strip()
        amt_text = self.amount_entry.get().strip()

        try:
            amount = float(amt_text)
            if amount <= 0:
                raise ValueError
        except:
            messagebox.showerror("Error", "Invalid amount.")
            return

        # find target wallet or entity
        target_wallet = self.session.query(Wallet).filter_by(wallet_number=tnum).first()
        target_entity = None

        if not target_wallet:
            target_entity = self.session.query(KSUEntity).filter_by(wallet_number=tnum).first()

        if not target_wallet and not target_entity:
            messagebox.showerror("Error", "Target wallet or entity does not exist.")
            return

        if self.wallet.balance < amount:
            messagebox.showerror("Error", "There is not enough money.")
            return

        # perform transfer
        self.wallet.balance -= amount
        if target_wallet:
            target_wallet.balance += amount
        else:
            target_entity.balance += amount

        self.session.commit()
        self.refresh_balance()
        messagebox.showinfo("Success", "Payment completed.")

    def back(self):
        self.on_close()
        import signup_window
        signup_window.signup()

    def on_close(self):
        self.session.close()
        self.master.destroy()
