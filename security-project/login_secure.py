import tkinter as tk                   #GUI library.
import sqlite3                         #sqlite3 library(database).
from tkinter import messagebox         #alerts.

def login():                           #login function.
    user = entry_user.get()            #read user input.
    pw = entry_pass.get()              #read pw input.

    db = sqlite3.connect("bank.db")    #connect to the database.
    cur = db.cursor()                  #cursor to run queries.

    query = "SELECT * FROM users WHERE username=? AND password=?"
                                       # protected: parameterized query.
                                       #??: placeholder.
    rows = cur.execute(query, (user, pw)).fetchall()      #values sent separately.
    db.close()                         #close connection.

    if len(rows) > 0:
        messagebox.showinfo("Login", "Welcome " + user)   #login success.
    else:
        messagebox.showerror("Login", "Wrong username or password")
                                                          #login failed. 

window = tk.Tk()                       #create window.
window.title("Bank Login")             #title.
window.geometry("300x200")             #size.

tk.Label(window, text="Username").pack()       #username label.
entry_user = tk.Entry(window)                  #input box.
entry_user.pack()                              #place it on the window.

tk.Label(window, text="Password").pack()       #password label.
entry_pass = tk.Entry(window, show="*")        #password input, hidden.
entry_pass.pack()                              #place it on the window.

tk.Button(window, text="Login", command=login).pack()  #login button.

window.mainloop()                                      #run the window.
