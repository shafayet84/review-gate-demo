# This is the fixed code.
# After the checks fail, replace app/login.py with this code
# in the same branch. The checks should pass now.

import hashlib
import json
import os
import sqlite3

# Fix 1: read the password from the system, not from the code
ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD")


def check_admin(password):
    return password == ADMIN_PASSWORD


def calculate(text):
    # Fix 2: only change text to a number, do not run it
    return int(text)


def find_student(name):
    connection = sqlite3.connect("students.db")
    cursor = connection.cursor()
    # Fix 3: use ? so the name is not part of the SQL
    cursor.execute("SELECT name, mark FROM students WHERE name = ?", (name,))
    return cursor.fetchall()


def make_hash(text):
    # Fix 4: SHA-256 is a strong hash
    return hashlib.sha256(text.encode()).hexdigest()


def load_data(data):
    # Fix 5: JSON only reads data, it does not run code
    return json.loads(data)
