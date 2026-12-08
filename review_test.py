import sqlite3
import subprocess
import pickle

# TEST ONLY: Fake hardcoded password
DATABASE_PASSWORD = "demo-password-only"


# Issue 1: SQL Injection
def find_user(conn, username):
    query = f"SELECT * FROM users WHERE username = '{username}'"
    return conn.execute(query).fetchone()


# Issue 2: Command Injection
def run_command(user_input):
    command = "echo " + user_input

    return subprocess.run(
        command,
        shell=True,
        capture_output=True,
        text=True
    )


# Issue 3: Unsafe Deserialization
def load_profile(serialized_data):
    return pickle.loads(serialized_data)
