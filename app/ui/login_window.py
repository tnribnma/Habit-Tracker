import tkinter as tk
from tkinter import ttk, messagebox
from auth import register_user, login_user

class LoginWindow:
    def __init__(self, root, on_login_success):
        self.root = root
        self.on_login_success = on_login_success
        self.setup_ui()

    def setup_ui(self):
        title = ttk.Label(self.root, text="Habit Tracker", font=("Helvetica", 24, "bold"))
        title.pack(pady=30)

        login_frame = ttk.LabelFrame(self.root, text="Login", padding=20)
        login_frame.pack(padx=50, pady=20, fill="x")

        ttk.Label(login_frame, text="Username:").pack(anchor="w", pady=5)
        self.username_var = tk.StringVar()
        ttk.Entry(login_frame, textvariable=self.username_var).pack(fill="x", pady=5)

        ttk.Label(login_frame, text="Password:").pack(anchor="w", pady=5)
        self.password_var = tk.StringVar()
        ttk.Entry(login_frame, textvariable=self.password_var, show="*").pack(fill="x", pady=5)

        ttk.Button(login_frame, text="Login", command=self.login).pack(pady=15)

        reg_frame = ttk.LabelFrame(self.root, text="Register", padding=20)
        reg_frame.pack(padx=50, pady=20, fill="x")

        ttk.Button(reg_frame, text="Create New Account", command=self.show_register).pack(pady=10)

    def login(self):
        username = self.username_var.get().strip()
        password = self.password_var.get().strip()

        if not username or not password:
            messagebox.showerror("Error", "Please enter username and password")
            return

        user_id = login_user(username, password)
        if user_id:
            messagebox.showinfo("Success", f"Welcome back, {username}!")
            self.on_login_success(user_id, username)
        else:
            messagebox.showerror("Error", "Invalid username or password")

    def show_register(self):
        reg_win = tk.Toplevel(self.root)
        reg_win.title("Register")
        reg_win.geometry("400x300")

        ttk.Label(reg_win, text="Username:").pack(pady=5)
        username_var = tk.StringVar()
        ttk.Entry(reg_win, textvariable=username_var).pack(pady=5)

        ttk.Label(reg_win, text="Password:").pack(pady=5)
        password_var = tk.StringVar()
        ttk.Entry(reg_win, textvariable=password_var, show="*").pack(pady=5)

        def register():
            if register_user(username_var.get().strip(), password_var.get().strip()):
                messagebox.showinfo("Success", "Account created successfully! You can now login.")
                reg_win.destroy()
            else:
                messagebox.showerror("Error", "Username already exists")

        ttk.Button(reg_win, text="Register", command=register).pack(pady=20)
