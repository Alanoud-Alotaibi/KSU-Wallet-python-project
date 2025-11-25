import tkinter as tk
from tkinter import messagebox
# need to redo for the database part not to be a dict
users = {
    "0000000000": {"password": "admin123", "type": "admin", "name": "System Admin"},
    "1234567890": {"password": "student123", "type": "student", "name": "John Smith"},
    "0987654321": {"password": "student123", "type": "student", "name": "Jane Doe"}
}

def check_login():
    user_id = id_entry.get()
    password = password_entry.get()
    
    #check ID is empty
    if user_id == "":
        messagebox.showerror("Error", "Please enter your ID")
        return
    
    #check password is empty
    if password == "":
        messagebox.showerror("Error", "Please enter your password")
        return
    
    #check ID has 10 digit
    if len(user_id) != 10:
        messagebox.showerror("Error", "ID must be exactly 10 digits")
        return
    
    #check ID digit
    if not user_id.isdigit():
        messagebox.showerror("Error", "ID must contain only numbers")
        return
    
    #check if user exists in our database
    if user_id in users:
        # Check if password is correct
        if password == users[user_id]["password"]:
            user_type = users[user_id]["type"]
            user_name = users[user_id]["name"]
            messagebox.showinfo("Success", f"Welcome {user_name}!")
            
            #open window based on user type
            if user_type == "student":
                open_student_window(user_id, user_name)
            else:
                open_admin_window(user_id, user_name)
        else:
            messagebox.showerror("Error", "Wrong password!")
    else:
        messagebox.showerror("Error", "User ID not found!")

def validate_id_input(event):
    user_id = id_entry.get()
    #clear previous error
    error_label.config(text="")
    
    #violation 
    if user_id:
        #only digit
        if not user_id.isdigit():
            error_label.config(text="ID must be only numbers!", fg="red")
        #must 10 digit
        elif len(user_id) > 10:
            error_label.config(text="ID must be 10 digits!", fg="red")
        #show green check
        else:
            remaining = 10 - len(user_id)
            if remaining > 0:
                error_label.config(text=f"{remaining} digits to go", fg="green")
            else:
                error_label.config(text="Ready to login!", fg="green")

def open_student_window(student_id, student_name):
    student_window = tk.Toplevel(root)
    student_window.title("Student Wallet")
    student_window.geometry("400x300")

    tk.Label(student_window, text=f"Welcome {student_name}",font=("Arial", 16, "bold")).pack(pady=20)
    tk.Label(student_window, text=f"Student ID: {student_id}",font=("Arial", 12)).pack(pady=10)
    tk.Label(student_window, text="This is your Student Wallet",font=("Arial", 12)).pack(pady=10)
    tk.Label(student_window, text="You can:\n• View your balance\n• Check transactions\n• Pay fees\n• See your schedule",justify="left").pack(pady=20)
    tk.Button(student_window, text="Close",command=student_window.destroy).pack(pady=10)

def open_admin_window(admin_id, admin_name):
    admin_window = tk.Toplevel(root)
    admin_window.title("Admin Panel")
    admin_window.geometry("400x300")
    
    tk.Label(admin_window, text=f"Welcome {admin_name}",font=("Arial", 16, "bold")).pack(pady=20) 
    tk.Label(admin_window, text=f"Admin ID: {admin_id}",font=("Arial", 12)).pack(pady=10)
    tk.Label(admin_window, text="This is Admin Panel",font=("Arial", 12)).pack(pady=10)
    tk.Label(admin_window, text="You can:\n• Manage students\n• View reports\n• System settings\n• User management",justify="left").pack(pady=20)
    tk.Button(admin_window, text="Close",command=admin_window.destroy).pack(pady=10)


root = tk.Tk()
root.title("University Login")
root.geometry("400x600")
title_label = tk.Label(root, text="University Login System",font=("Arial", 18, "bold"))
title_label.pack(pady=20)
frame = tk.Frame(root)
frame.pack(pady=20)

#ID input
tk.Label(frame, text="Student/Admin ID:", font=("Arial", 12)).grid(row=0, column=0, sticky="w", pady=5)
id_entry = tk.Entry(frame, width=20, font=("Arial", 12))
id_entry.grid(row=0, column=1, pady=5, padx=10)
id_entry.bind("<KeyRelease>", validate_id_input)  # Check typing in real-time

#password input
tk.Label(frame, text="Password:", font=("Arial", 12)).grid(row=1, column=0, sticky="w", pady=5)
password_entry = tk.Entry(frame, width=20, show="*", font=("Arial", 12))
password_entry.grid(row=1, column=1, pady=5, padx=10)

#error message 
error_label = tk.Label(frame, text="", font=("Arial", 10))
error_label.grid(row=2, column=0, columnspan=2, pady=10)

#login button
login_button = tk.Button(root, text="LOGIN", command=check_login, 
                        bg="blue", fg="white", font=("Arial", 12,"bold"),
                        width=15, height=2)
login_button.pack(pady=20)

instructions = tk.Label(root, text="Instructions:\n• ID must be 10 digits\n• Admin: 0000000000 / admin123\n• Student: 1234567890 / student123",
                       justify="left", fg="gray")
instructions.pack(pady=20)

#press enter to login
root.bind('<Return>', lambda event: check_login())

root.mainloop()