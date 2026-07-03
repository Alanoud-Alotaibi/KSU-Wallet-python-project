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
        self.root.title("KSU Wallet - Admin Console")
        self.root.geometry("480x480")
        self.root.configure(bg="#F4F6F9")

        # Bind closing event to release db connection
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)

        # Style tab design
        style = ttk.Style()
        style.theme_use('default')
        style.configure('TNotebook', background='#F4F6F9', borderwidth=0)
        style.configure('TNotebook.Tab', font=('Segoe UI', 10, 'bold'), padding=[15, 6], background='#E0E0E0')
        style.map('TNotebook.Tab', background=[('selected', '#FFFFFF')], foreground=[('selected', '#006633')])

        # Notebook (tabs)
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(expand=True, fill="both", padx=15, pady=15)

        # Create tabs
        self.setup_view_tab()
        self.setup_add_tab()
        self.setup_manage_tab()

        self.root.mainloop()

    # ==========================
    # VIEW TAB
    # ==========================
    def setup_view_tab(self):
        tab_view = tk.Frame(self.notebook, bg="#FFFFFF", padx=20, pady=20)
        self.notebook.add(tab_view, text="View Balance")

        tk.Label(
            tab_view, 
            text="Registered KSU Entities", 
            font=("Segoe UI", 12, "bold"), 
            fg="#333333", 
            bg="#FFFFFF"
        ).pack(anchor="w", pady=(0, 15))

        self.entity_combo = ttk.Combobox(tab_view, font=("Segoe UI", 10), state="readonly")
        self.entity_combo.pack(fill="x", pady=(0, 15))

        # Balance Card Container
        bal_card = tk.Frame(tab_view, bg="#F0F2F5", padx=15, pady=15)
        bal_card.pack(fill="x", pady=(0, 20))

        tk.Label(bal_card, text="Current Balance", font=("Segoe UI", 9), fg="#666666", bg="#F0F2F5").pack(anchor="w")
        self.balance_label = tk.Label(bal_card, text="--.-- SR", font=("Segoe UI", 18, "bold"), fg="#006633", bg="#F0F2F5")
        self.balance_label.pack(anchor="w", pady=(2, 0))

        # View button
        self.view_btn = tk.Button(
            tab_view, 
            text="Refresh Balance", 
            font=("Segoe UI", 10, "bold"), 
            bg="#006633", 
            fg="white", 
            bd=0, 
            relief="flat",
            activebackground="#004d26",
            activeforeground="white",
            command=self.show_balance
        )
        self.view_btn.pack(fill="x", ipady=8)
        self.view_btn.bind("<Enter>", lambda e: self.view_btn.config(bg="#004d26"))
        self.view_btn.bind("<Leave>", lambda e: self.view_btn.config(bg="#006633"))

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
            self.balance_label.config(text=f"{entity.balance:.2f} SR")
        else:
            messagebox.showerror("Error", "Entity not found")

    # ==========================
    # ADD TAB
    # ==========================
    def setup_add_tab(self):
        tab_add = tk.Frame(self.notebook, bg="#FFFFFF", padx=20, pady=20)
        self.notebook.add(tab_add, text="Add Entity")

        tk.Label(
            tab_add, 
            text="Create New KSU Entity", 
            font=("Segoe UI", 12, "bold"), 
            fg="#333333", 
            bg="#FFFFFF"
        ).pack(anchor="w", pady=(0, 15))

        tk.Label(tab_add, text="Entity Name", font=("Segoe UI", 10, "bold"), fg="#666666", bg="#FFFFFF").pack(anchor="w", pady=(0, 5))
        
        self.entity_entry = tk.Entry(tab_add, font=("Segoe UI", 11), bg="#F0F2F5", bd=0, relief="flat", insertbackground="black")
        self.entity_entry.pack(fill="x", ipady=8, pady=(0, 25))

        self.submit_btn = tk.Button(
            tab_add, 
            text="Submit Entity", 
            font=("Segoe UI", 11, "bold"), 
            bg="#006633", 
            fg="white", 
            bd=0, 
            relief="flat",
            activebackground="#004d26",
            activeforeground="white",
            command=self.add_entity
        )
        self.submit_btn.pack(fill="x", ipady=8)
        self.submit_btn.bind("<Enter>", lambda e: self.submit_btn.config(bg="#004d26"))
        self.submit_btn.bind("<Leave>", lambda e: self.submit_btn.config(bg="#006633"))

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
        tab_manage = tk.Frame(self.notebook, bg="#FFFFFF", padx=20, pady=20)
        self.notebook.add(tab_manage, text="Manage Operations")

        tk.Label(
            tab_manage, 
            text="System Operations", 
            font=("Segoe UI", 12, "bold"), 
            fg="#333333", 
            bg="#FFFFFF"
        ).pack(anchor="w", pady=(0, 20))

        # Pay Stipends Button
        self.stipends_btn = tk.Button(
            tab_manage, 
            text="Pay Student Stipends (1000 SR)", 
            font=("Segoe UI", 10, "bold"), 
            bg="#1A5276", 
            fg="white", 
            bd=0, 
            relief="flat", 
            activebackground="#154360",
            activeforeground="white",
            command=self.pay_stipends
        )
        self.stipends_btn.pack(fill="x", ipady=10, pady=10)
        self.stipends_btn.bind("<Enter>", lambda e: self.stipends_btn.config(bg="#154360"))
        self.stipends_btn.bind("<Leave>", lambda e: self.stipends_btn.config(bg="#1A5276"))

        # Cash Out Button
        self.cash_btn = tk.Button(
            tab_manage, 
            text="Reset Entity Balances (Cash Out)", 
            font=("Segoe UI", 10, "bold"), 
            bg="#E74C3C", 
            fg="white", 
            bd=0, 
            relief="flat", 
            activebackground="#C0392B",
            activeforeground="white",
            command=self.cash_out
        )
        self.cash_btn.pack(fill="x", ipady=10, pady=10)
        self.cash_btn.bind("<Enter>", lambda e: self.cash_btn.config(bg="#C0392B"))
        self.cash_btn.bind("<Leave>", lambda e: self.cash_btn.config(bg="#E74C3C"))

        # Separator
        sep = tk.Frame(tab_manage, height=1, bg="#E0E0E0")
        sep.pack(fill="x", pady=15)

        # Back to login Button
        self.back_btn = tk.Button(
            tab_manage, 
            text="Log Out", 
            font=("Segoe UI", 10, "bold"), 
            bg="#757575", 
            fg="white", 
            bd=0, 
            relief="flat", 
            activebackground="#616161",
            activeforeground="white",
            command=self.go_back
        )
        self.back_btn.pack(fill="x", ipady=10, pady=10)
        self.back_btn.bind("<Enter>", lambda e: self.back_btn.config(bg="#616161"))
        self.back_btn.bind("<Leave>", lambda e: self.back_btn.config(bg="#757575"))

    def pay_stipends(self):
        """Deposit 1000 SR to each student's wallet"""
        try:
            from student import Student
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
        self.on_close()
        from signup_window import signup
        signup()

    def on_close(self):
        self.session.close()
        self.root.destroy()
