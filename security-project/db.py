import sqlite3                           #sqlite3 library.

conn = sqlite3.connect("bank.db")        #connect to database.
cur = conn.cursor()                      #cursor to run commands.

cur.execute("""CREATE TABLE IF NOT EXISTS users (
    username TEXT,
    password TEXT,
    balance INTEGER
)""")                                    #create users table.

                                         
cur.execute("DELETE FROM users")         #clear old rows.

#add fake accounts. 

cur.execute("INSERT INTO users VALUES ('ayah', 'ayah2020', 7000000)")
cur.execute("INSERT INTO users VALUES ('ahmed','ahmed2021', 500000)")
cur.execute("INSERT INTO users VALUES ('maha', 'maha2025', 1000000)")
cur.execute("INSERT INTO users VALUES ('toka', 'pass123', 50000)")
cur.execute("INSERT INTO users VALUES ('mona', 'mona2020', 142000)")
cur.execute("INSERT INTO users VALUES ('jana', 'jana2013', 20000)")
cur.execute("INSERT INTO users VALUES ('fatma', 'fatma2020', 40000)")
cur.execute("INSERT INTO users VALUES ('nouh', 'nouh2029', 9000000)")


conn.commit()       #save changes.
conn.close()        #close connection.

#success message.
print("The Database has been created Successfully!")
