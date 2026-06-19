import tkinter as tk
from tkinter import ttk
from datetime import datetime
from ui.components import create_button, create_label, show_message
from habit_manager import add_habit, get_user_habits, delete_habit, mark_habit_completed, get_habit_streak, get_habit_history

class MainWindow:
    def __init__(self, root, user_id):
        self.root = root
        self.user_id = user_id
        self.habits = []
        self.create_main_ui()
        self.refresh_habits()

    def create_main_ui(self):
        for widget in self.root.winfo_children():
            widget.destroy()

        self.main_frame = ttk.Frame(self.root, padding="10")
        self.main_frame.pack(fill=tk.BOTH, expand=True)

        header = ttk.Frame(self.main_frame)
        header.pack(fill=tk.X, pady=5)
        create_label(header, text=f"Habit Tracker - Welcome User {self.user_id}",
                    font=("Helvetica", 14, "bold")).pack(side=tk.LEFT)
        create_button(header, text="Logout", command=self.logout).pack(side=tk.RIGHT)

        add_frame = ttk.LabelFrame(self.main_frame, text="Add New Habit", padding=10)
        add_frame.pack(fill=tk.X, pady=10)

        ttk.Label(add_frame, text="Habit Name:").grid(row=0, column=0, sticky="w")
        self.new_habit_name = ttk.Entry(add_frame, width=30)
        self.new_habit_name.grid(row=0, column=1, padx=5)

        ttk.Label(add_frame, text="Description:").grid(row=1, column=0, sticky="w")
        self.new_habit_desc = ttk.Entry(add_frame, width=30)
        self.new_habit_desc.grid(row=1, column=1, padx=5)

        create_button(add_frame, text="Add Habit", command=self.add_new_habit).grid(row=2, column=1, pady=5)

        self.habits_frame = ttk.LabelFrame(self.main_frame, text="Your Habits", padding=10)
        self.habits_frame.pack(fill=tk.BOTH, expand=True, pady=10)

        self.tree = ttk.Treeview(self.habits_frame, columns=("ID", "Name", "Streak", "Description"), show="headings")
        self.tree.heading("ID", text="ID")
        self.tree.heading("Name", text="Habit")
        self.tree.heading("Streak", text="Current Streak")
        self.tree.heading("Description", text="Description")
        self.tree.column("ID", width=50)
        self.tree.column("Name", width=150)
        self.tree.column("Streak", width=100)
        self.tree.column("Description", width=250)
        self.tree.pack(fill=tk.BOTH, expand=True)

        btn_frame = ttk.Frame(self.main_frame)
        btn_frame.pack(fill=tk.X, pady=5)

        create_button(btn_frame, text="Mark Completed Today", command=self.mark_selected_completed).pack(side=tk.LEFT, padx=5)
        create_button(btn_frame, text="Delete Selected", command=self.delete_selected).pack(side=tk.LEFT, padx=5)
        create_button(btn_frame, text="Refresh", command=self.refresh_habits).pack(side=tk.LEFT, padx=5)

        self.status_label = create_label(self.main_frame, text="")
        self.status_label.pack(pady=5)

    def refresh_habits(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

        self.habits = get_user_habits(self.user_id)
        for habit in self.habits:
            habit_id, name, desc, _ = habit
            streak = get_habit_streak(habit_id)
            self.tree.insert("", "end", values=(habit_id, name, streak, desc or ""))

    def add_new_habit(self):
        name = self.new_habit_name.get().strip()
        desc = self.new_habit_desc.get().strip()

        if not name:
            show_message("Error", "Habit name is required", True)
            return

        add_habit(self.user_id, name, desc)
        show_message("Success", "Habit added successfully!")
        self.new_habit_name.delete(0, tk.END)
        self.new_habit_desc.delete(0, tk.END)
        self.refresh_habits()

    def mark_selected_completed(self):
        selected = self.tree.selection()
        if not selected:
            show_message("Error", "Please select a habit", True)
            return

        habit_id = self.tree.item(selected[0])["values"][0]
        if mark_habit_completed(habit_id):
            show_message("Success", "Habit marked as completed for today!")
        else:
            show_message("Info", "Already marked for today")
        self.refresh_habits()

    def delete_selected(self):
        selected = self.tree.selection()
        if not selected:
            show_message("Error", "Please select a habit", True)
            return

        if not messagebox.askyesno("Confirm", "Delete this habit and its history?"):
            return

        habit_id = self.tree.item(selected[0])["values"][0]
        delete_habit(habit_id)
        show_message("Success", "Habit deleted")
        self.refresh_habits()

    def logout(self):
        from ui.login_window import LoginWindow
        LoginWindow(self.root, self.on_login_success)

    def on_login_success(self, user_id):
        MainWindow(self.root, user_id)
