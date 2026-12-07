import sqlite3

conn = sqlite3.connect("bank.db")
cur = conn.cursor()

cur.execute("""CREATE TABLE IF NOT EXISTS users (
    username TEXT,
    password TEXT,
    balance INTEGER
)""")

# بنمسح اللي فات عشان ميتكررش كل مرة
cur.execute("DELETE FROM users")

cur.execute("INSERT INTO users VALUES ('ayah', 'ayah2020', 7000000)")
cur.execute("INSERT INTO users VALUES ('ahmed','ahmed2021', 500000)")
cur.execute("INSERT INTO users VALUES ('maha', 'maha2025', 1000000)")
cur.execute("INSERT INTO users VALUES ('toka', 'pass123', 50000)")
cur.execute("INSERT INTO users VALUES ('mona', 'mona2020', 142000)")
cur.execute("INSERT INTO users VALUES ('jana', 'jana2013', 20000)")
cur.execute("INSERT INTO users VALUES ('fatma', 'fatma2020', 40000)")
cur.execute("INSERT INTO users VALUES ('nouh', 'nouh2029', 9000000)")

conn.commit()
conn.close()

print("The Database has been created Successfully!")