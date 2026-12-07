import os
import pickle
import random
import tempfile
import requests
import yaml


# ISSUE 1: Unsafe eval - arbitrary code execution
def calculate(expression):
    return eval(expression)


# ISSUE 2: Unsafe deserialization
def load_object(data):
    return pickle.loads(data)


# ISSUE 3: SSL certificate verification disabled
def fetch_data(url):
    response = requests.get(url, verify=False)
    return response.text


# ISSUE 4: Weak random number generator for security token
def generate_token():
    return str(random.randint(100000, 999999))


# ISSUE 5: Unsafe YAML loading
def load_config(config_data):
    return yaml.load(config_data)


# ISSUE 6: Insecure temporary file creation
def create_temp_file():
    return tempfile.mktemp()


# ISSUE 7: Excessive file permissions
def make_file_public(filepath):
    os.chmod(filepath, 0o777)
