
import pickle
import sqlite3
import subprocess


# Issue 1: SQL Injection
def search_user(conn, username):
    query = f"SELECT * FROM users WHERE username = '{username}'"
    return conn.execute(query).fetchone()


# Issue 2: Command Injection
def generate_report(filename):
    command = "cat " + filename

    return subprocess.run(
        command,
        shell=True,
        capture_output=True,
        text=True
    )


# Issue 3: Unsafe Deserialization
def load_user_profile(serialized_data):
    return pickle.loads(serialized_data)


# Issue 4: Incorrect Input Handling
def calculate_average(values):
    return sum(values) / len(values)
