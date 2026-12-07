# SQL Injection Demo: Vulnerable vs Protected Login

A small Python + Tkinter bank login screen connected to an SQLite database, built as an Information Security course project (Group 17, OWASP Injection).

## What it shows
- db.py creates bank.db with a users table and fake accounts.
- login_unsafe.py builds the SQL query by pasting user input into the statement, so it is vulnerable to SQL injection.
- login_secure.py uses a parameterized query, so user input is treated as data, not as code.

## How to run
python db.py
python login_unsafe.py
python login_secure.py

## The test
Username: x
Password: ' OR '1'='1
- login_unsafe.py logs in even though the user does not exist.
- login_secure.py rejects it with Wrong username or password.

## Fix
Use parameterized queries with placeholders instead of string concatenation, validate input on the server side, and store hashed passwords.

## Note
All accounts are fake and the project is for educational use only.
