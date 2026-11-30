# This is the code with 5 planted security flaws.
# Copy this into app/login.py in a NEW branch and open a pull request.
# The scanners should find the flaws and the checks should fail.

import hashlib
import pickle
import sqlite3

# Flaw 1: password is written inside the code
ADMIN_PASSWORD = "admin123"


def check_admin(password):
    return password == ADMIN_PASSWORD


def calculate(text):
    # Flaw 2: eval runs any text as code
    return eval(text)


def find_student(name):
    connection = sqlite3.connect("students.db")
    cursor = connection.cursor()
    # Flaw 3: SQL is made by joining strings (SQL injection)
    query = "SELECT name, mark FROM students WHERE name = '" + name + "'"
    cursor.execute(query)
    return cursor.fetchall()


def make_hash(text):
    # Flaw 4: MD5 is a weak hash
    return hashlib.md5(text.encode()).hexdigest()


def load_data(data):
    # Flaw 5: pickle can run bad code from unknown data
    return pickle.loads(data)
