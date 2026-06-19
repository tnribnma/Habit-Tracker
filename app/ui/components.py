import tkinter as tk
from tkinter import ttk, messagebox

def create_button(parent, text, command, **kwargs):
    btn = ttk.Button(parent, text=text, command=command, **kwargs)
    return btn

def create_entry(parent, **kwargs):
    entry = ttk.Entry(parent, **kwargs)
    return entry

def create_label(parent, text, **kwargs):
    lbl = ttk.Label(parent, text=text, **kwargs)
    return lbl

def show_message(title, message, error=False):
    if error:
        messagebox.showerror(title, message)
    else:
        messagebox.showinfo(title, message)
