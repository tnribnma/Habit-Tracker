import tkinter as tk
from ui.login_window import LoginWindow
from database import init_db

def on_login_success(user_id, username):
    print(f"✅ User {username} (ID: {user_id}) logged in successfully!")
    root.destroy()

    main_root = tk.Tk()
    main_root.title("Habit Tracker - Dashboard")
    main_root.geometry("1000x700")

    from ui.main_window import MainWindow
    MainWindow(main_root, user_id, username)
    main_root.mainloop()

if __name__ == "__main__":
    init_db()

    root = tk.Tk()
    root.title("Habit Tracker - Login")
    root.geometry("800x500")

    app = LoginWindow(root, on_login_success)
    root.mainloop()
