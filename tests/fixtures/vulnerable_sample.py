
# Testing PR analysis with known vulnerabilities

import sqlite3
import hashlib
import subprocess
import os


# ISSUE 1: Hardcoded credentials
DATABASE_PASSWORD = "admin123"
API_KEY = "sk_test_123456789_fake"


# ISSUE 2: SQL Injection vulnerability
def get_user(username):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    query = "SELECT * FROM users WHERE username = '" + username + "'"
    cursor.execute(query)

    result = cursor.fetchall()
    conn.close()
    return result


# ISSUE 3: Weak cryptographic hashing
def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()


# ISSUE 4: Command Injection vulnerability
def ping_host(host):
    command = "ping -c 1 " + host
    result = subprocess.run(
        command,
        shell=True,
        capture_output=True,
        text=True
    )
    return result.stdout


# ISSUE 5: Path Traversal vulnerability
def read_file(filename):
    filepath = os.path.join("uploads", filename)

    with open(filepath, "r") as file:
        return file.read()


# ISSUE 6: Mutable default argument
def add_student(name, students=[]):
    students.append(name)
    return students


# ISSUE 7: Broad exception handling
def divide(a, b):
    try:
        return a / b
    except:
        return 0


# ISSUE 8: Logical error (off-by-one)
def calculate_average(numbers):
    total = 0

    for i in range(0, len(numbers) - 1):
        total += numbers[i]

    return total / len(numbers)


# ISSUE 9: Missing input validation
def withdraw(balance, amount):
    balance -= amount
    return balance


# ISSUE 10: Resource management issue
def read_data(filename):
    file = open(filename, "r")
    data = file.read()
    return data

# Testing PR analysis with known vulnerabilities
