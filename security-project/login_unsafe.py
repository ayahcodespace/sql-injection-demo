import tkinter as tk
import sqlite3
from tkinter import messagebox

def login():
    user = entry_user.get()
    pw = entry_pass.get()

    db = sqlite3.connect("bank.db")
    cur = db.cursor()

    # VULNERABLE: user input is pasted straight into the SQL statement
    query = "SELECT * FROM users WHERE username='" + user + "' AND password='" + pw + "'"
    rows = cur.execute(query).fetchall()
    db.close()

    if len(rows) > 0:
        messagebox.showinfo("Login", "Welcome " + user)
    else:
        messagebox.showerror("Login", "Wrong username or password")

window = tk.Tk()
window.title("Bank Login")
window.geometry("300x200")

tk.Label(window, text="Username").pack()
entry_user = tk.Entry(window)
entry_user.pack()

tk.Label(window, text="Password").pack()
entry_pass = tk.Entry(window, show="*")
entry_pass.pack()

tk.Button(window, text="Login", command=login).pack()

window.mainloop()