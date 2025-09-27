import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import backend  # <-- this is your final code file, rename if needed

# GUI Window
root = tk.Tk()
root.title("Mentor-Mentee Progress Tracker")
root.geometry("600x400")

# --- Helper Functions to connect backend with GUI ---

def add_mentee():
    backend.collect_mentee_data()
    messagebox.showinfo("Done", "Mentee added successfully!")

def update_mentee():
    backend.update_mentee_data()
    messagebox.showinfo("Done", "Mentee updated successfully!")

def delete_mentee():
    backend.delete_mentee()
    messagebox.showinfo("Done", "Mentee deleted successfully!")

def view_by_roll():
    backend.view_mentee_by_rollno()

def list_all():
    backend.list_mentees()

# --- Mentor Menu ---
def mentor_menu():
    mentor_win = tk.Toplevel(root)
    mentor_win.title("Mentor Dashboard")
    mentor_win.geometry("400x400")

    ttk.Button(mentor_win, text="Add Mentee Data", command=add_mentee).pack(pady=10)
    ttk.Button(mentor_win, text="Update Mentee Data", command=update_mentee).pack(pady=10)
    ttk.Button(mentor_win, text="List All Mentees", command=list_all).pack(pady=10)
    ttk.Button(mentor_win, text="Delete Mentee", command=delete_mentee).pack(pady=10)
    ttk.Button(mentor_win, text="View Mentee Progress by Roll No", command=view_by_roll).pack(pady=10)

# --- Mentee Menu ---
def mentee_menu():
    mentee_win = tk.Toplevel(root)
    mentee_win.title("Mentee Dashboard")
    mentee_win.geometry("400x200")

    ttk.Button(mentee_win, text="View My Progress", command=view_by_roll).pack(pady=20)

# --- Role Selection ---
tk.Label(root, text="Welcome to Mentor-Mentee System", font=("Arial", 16)).pack(pady=20)

ttk.Button(root, text="Login as Mentor", command=mentor_menu).pack(pady=20)
ttk.Button(root, text="Login as Mentee", command=mentee_menu).pack(pady=20)

# Run GUI
root.mainloop()
