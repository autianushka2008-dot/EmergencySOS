from tkinter import *
from tkinter import messagebox
import sqlite3
import os

from database import create_database

create_database()


def user_exists():
    conn = sqlite3.connect("contacts.db")
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM users")
    count = cursor.fetchone()[0]

    conn.close()

    return count > 0


def open_dashboard():
    root.destroy()
    os.system("python dashboard.py")


def register():
    conn = sqlite3.connect("contacts.db")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO users (name, phone, contact1, contact2, contact3)
    VALUES (?, ?, ?, ?, ?)
    """, (
        fields["Name"].get(),
        fields["Phone"].get(),
        fields["Emergency Contact 1"].get(),
        fields["Emergency Contact 2"].get(),
        fields["Emergency Contact 3"].get()
    ))

    conn.commit()
    conn.close()

    messagebox.showinfo("Success", "Registration Successful")

    open_dashboard()


if user_exists():
    os.system("python dashboard.py")
    exit()


root = Tk()
root.title("Registration")
root.geometry("500x650")
root.configure(bg="#ffe6ea")

Label(
    root,
    text="Register Once",
    font=("Arial", 24, "bold"),
    bg="#ffe6ea",
    fg="red"
).pack(pady=20)

labels = [
    "Name",
    "Phone",
    "Emergency Contact 1",
    "Emergency Contact 2",
    "Emergency Contact 3"
]

fields = {}

for label in labels:
    Label(root, text=label, bg="#ffe6ea").pack()
    entry = Entry(root, width=35)
    entry.pack(pady=5)
    fields[label] = entry

Button(
    root,
    text="REGISTER",
    bg="red",
    fg="white",
    font=("Arial", 16),
    command=register
).pack(pady=30)

root.mainloop()