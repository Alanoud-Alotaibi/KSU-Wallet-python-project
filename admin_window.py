import tkinter as tk
from tkinter import ttk, messagebox
from database import SessionLocal
from KSUEntity import KSUEntity
from datetime import datetime
import random


class AdminWindow:
    def __init__(self):
        """Initialize Admin Window"""
        self.session = SessionLocal()

        # Root window
        self.root = tk.Tk()
        self.root.title("KSU Entity Management – Admin")
        self.root.geometry("500x500")

        # Notebook (tabs)
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(expand=True, fill="both")

        # Create tabs
        self.setup_view_tab()
        self.setup_add_tab()
        self.setup_manage_tab()

        self.root.mainloop()

    # ==========================
    # VIEW TAB
    # ==========================
    def setup_view_tab(self):
        tab_view = tk.Frame(self.notebook)
        self.notebook.add(tab_view, text="View")

        tk.Label(tab_view, text="Registered KSU Entities:", font=("Arial", 12)).pack(pady=10)

        self.entity_combo = ttk.Combobox(tab_view, width=40, state="readonly")
        self.entity_combo.pack(pady=10)

        self.balance_label = tk.Label(tab_view, text="", font=("Arial", 12))
        self.balance_label.pack(pady=10)

        # ✅ This calls the method defined below
        tk.Button(tab_view, text="View Balance", command=self.show_balance).pack(pady=5)

        self.load_entities()

    def load_entities(self):
        """Populate the dropdown with all entities"""
        entities = self.session.query(KSUEntity).all()
        self.entity_combo["values"] = [e.name for e in entities]

    def show_balance(self):
        """Display the selected entity's balance"""
        name = self.entity_combo.get()
        if not name:
            messagebox.showerror("Error", "Please select an entity")
            return

        entity = self.session.query(KSUEntity).filter_by(name=name).first()
        if entity:
            self.balance_label.config(text=f"Current balance: {entity.balance:.2f} SR")
        else:
            messagebox.showerror("Error", "Entity not found")

    # ==========================
    # ADD TAB
    # ==========================
    def setup_add_tab(self):
        tab_add = tk.Frame(self.notebook)
        self.notebook.add(tab_add, text="Add")

        tk.Label(tab_add, text="Create New KSU Entity:", font=("Arial", 12)).pack(pady=10)
        tk.Label(tab_add, text="Entity Name:", font=("Arial", 12)).pack(pady=5)

        self.entity_entry = tk.Entry(tab_add, width=30, font=("Arial", 10))
        self.entity_entry.pack(pady=5)

        tk.Button(tab_add, text="Submit", command=self.add_entity).pack(pady=15)

    def add_entity(self):
        """Add a new entity record"""
        name = self.entity_entry.get().strip()

        if not name:
            messagebox.showerror("Error", "Please enter an entity name")
            return

        check = self.session.query(KSUEntity).filter_by(name=name).first()
        if check:
            messagebox.showerror("Error", "Entity already exists!")
            return

        wallet_number = str(random.randint(1000000000, 9999999999))
        new_entity = KSUEntity(name=name, wallet_number=wallet_number)
        self.session.add(new_entity)
        self.session.commit()

        messagebox.showinfo(
            "Success",
            f"Entity '{name}' created successfully!\n"
            f"Wallet Number: {wallet_number}\n"
            f"Type: KSU\n"
            f"Initial Balance: 0 SR\n"
            f"Created: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
        )

        self.entity_entry.delete(0, tk.END)
        self.load_entities()

    # ==========================
    # MANAGE TAB
    # ==========================
    def setup_manage_tab(self):
        tab_manage = tk.Frame(self.notebook)
        self.notebook.add(tab_manage, text="Manage")

        tk.Button(
            tab_manage, text="Pay Stipends",
            command=self.pay_stipends, width=20, height=2
        ).pack(pady=15)

        tk.Button(
            tab_manage, text="Cash Out",
            command=self.cash_out, width=20, height=2
        ).pack(pady=15)

        tk.Button(
            tab_manage, text="Back to Sign Up",
            command=self.go_back, width=20, height=2
        ).pack(pady=15)

    def pay_stipends(self):
        """Deposit 1000 SR to each student's wallet"""
        try:
            from Student import Student
            from wallet import Wallet

            students = self.session.query(Student).all()
            count = 0
            for s in students:
                wallet = self.session.query(Wallet).filter_by(wallet_number=s.wallet_number).first()
                if wallet:
                    wallet.balance += 1000
                    count += 1

            self.session.commit()
            messagebox.showinfo("Success", f"1000 SR added to {count} student wallets.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def cash_out(self):
        """Reset all entity balances to 0"""
        entities = self.session.query(KSUEntity).all()
        for e in entities:
            e.balance = 0
        self.session.commit()
        messagebox.showinfo("Success", "All entity balances reset to zero.")

    def go_back(self):
        """Return to sign-up window"""
        self.session.close()
        self.root.destroy()
        from signup import signup
        signup()
