import tkinter as tk
from tkinter import ttk, messagebox
from database import SessionLocal
from KSUEntity import KSUEntity
from datetime import datetime
import random


session = SessionLocal()

root = tk.Tk()    
root.title("KSU Entity Management – Admin")
root.geometry("450x450")

notebook = ttk.Notebook(root) 
notebook.pack(expand=True, fill="both") 

#  VIEW TAB
tab_view = tk.Frame(notebook)
notebook.add(tab_view, text="View")

label1 = tk.Label(tab_view, text="Registered KSU Entities:", font=("Arial", 12))
label1.pack(pady=10)

entity_combo = ttk.Combobox(tab_view, width=40, state="readonly")
entity_combo.pack(pady=10)

 def load_entities():
    entities = session.query(KSUEntity).all()
    names = []
    for e in entities:
        names.append(e.name)
    entity_combo["values"] = names

load_entities()

balance_label = tk.Label(tab_view, text="", font=("Arial", 12))
balance_label.pack(pady=10)

def show_balance():
    name = entity_combo.get()
    if name == "":
        messagebox.showerror("Error", "Please select an entity")
        return

    entity = session.query(KSUEntity).filter_by(name=name).first()
    if entity:
        balance_label.config(text=f"Current balance: {entity.balance} SR")

btn_balance = tk.Button(tab_view, text="View Balance", command=show_balance)
btn_balance.pack(pady=5)

# ADD TAB
tab_add = tk.Frame(notebook)
notebook.add(tab_add, text="Add")

label2 = tk.Label(tab_add, text="Create New KSU Entity:", font=("Arial", 12))
label2.pack(pady=10)

entity_label = tk.Label(tab_add, text="Entity Name:", font=("Arial", 12))
entity_label.pack(pady=5)

entity_entry = tk.Entry(tab_add, width=30, font=("Arial", 10))
entity_entry.pack(pady=5)

def add_entity():
    name =entity_entry.get().strip()

    if name == "":
        messagebox.showerror("Error", "Please enter an entity name")
        return

    check = session.query(KSUEntity).filter_by(name=name).first()
    if check:
        messagebox.showerror("Error", "Entity already exists!")
        return

  
    wallet_number = str(random.randint(1000000000, 9999999999))

   
    new_entity = KSUEntity(
        name=name,
        wallet_number=wallet_number
    )

    session.add(new_entity)
    session.commit()

    messagebox.showinfo("Success",
                        f"Entity '{name}' created successfully!\n"
                        f"Wallet Number: {wallet_number}\n"
                        f"Type: KSU\n"
                        f"Initial Balance: 0 SR\n"
                        f"Created: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    entity_entry.delete(0, tk.END)
    load_entities()


btn_submit = tk.Button(tab_add, text="Submit", command=add_entity)
btn_submit.pack(pady=15)

root.mainloop()
