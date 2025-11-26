# needs changes

import tkinter as tk
from tkinter import messagebox

from database import SessionLocal
from  student import Student
from  wallet import Wallet


class StudentWalletWindow:

    def __init__(self, master, student_id):
        self.master = master
        self.master.title("Student Wallet")

        self.session = SessionLocal()
        self.student_id = student_id

        # Load student and wallet
        self.student = self.session.query(Student).filter_by(student_id=student_id).first()
        self.wallet = self.session.query(Wallet).filter_by(wallet_number=self.student.wallet_number).first()

        # ----------------------------------- UI -----------------------------------

        tk.Label(master, text="Your Wallet Number:").grid(row=0, column=0, sticky="w")
        self.wallet_label = tk.Label(master, text=self.wallet.wallet_number)
        self.wallet_label.grid(row=0, column=1)

        tk.Label(master, text="Current Balance:").grid(row=1, column=0, sticky="w")
        self.balance_label = tk.Label(master, text=f"{self.wallet.balance:.2f} SR")
        self.balance_label.grid(row=1, column=1)

        tk.Label(master, text="Target Wallet Number:").grid(row=2, column=0, sticky="w")
        self.target_entry = tk.Entry(master)
        self.target_entry.grid(row=2, column=1)

        tk.Label(master, text="Amount:").grid(row=3, column=0, sticky="w")
        self.amount_entry = tk.Entry(master)
        self.amount_entry.grid(row=3, column=1)

        tk.Button(master, text="Pay", command=self.pay).grid(row=4, column=0, pady=10)
        tk.Button(master, text="Back", command=self.back).grid(row=4, column=1, pady=10)

    # --------------------------- Functions ---------------------------

    def refresh_balance(self):
        """Refreshes the displayed balance."""
        self.session.refresh(self.wallet)
        self.balance_label.config(text=f"{self.wallet.balance:.2f} SR")

    def pay(self):
        target_wallet_number = self.target_entry.get().strip()
        amount_text = self.amount_entry.get().strip()

        # Validate amount
        try:
            amount = float(amount_text)
            if amount <= 0:
                raise ValueError
        except:
            messagebox.showerror("Error", "Invalid amount.")
            return

        # Find target wallet
        target_wallet = self.session.query(Wallet).filter_by(wallet_number=target_wallet_number).first()

        if not target_wallet:
            messagebox.showerror("Error", "Target wallet does not exist.")
            return

        # Check balance
        if self.wallet.balance < amount:
            messagebox.showerror("Error", "There is not enough money.")
            return

        # Transfer money
        self.wallet.balance -= amount
        target_wallet.balance += amount
        self.session.commit()

        self.refresh_balance()
        messagebox.showinfo("Success", "Payment completed.")

    def back(self):
        self.master.destroy()
        # You can redirect to SignupWindow or LoginWindow here
