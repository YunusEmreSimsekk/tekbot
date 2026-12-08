# auth.py

import json
import os
import hashlib

USERS_FILE = "users.json"

def load_users():
    if not os.path.exists(USERS_FILE):
        return {}
    with open(USERS_FILE, "r") as f:
        return json.load(f)

def save_users(users):
    with open(USERS_FILE, "w") as f:
        json.dump(users, f)

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def authenticate(email, password):
    users = load_users()
    return email in users and users[email] == hash_password(password)

def register_user(email, password):
    users = load_users()
    if email in users:
        return False  # Zaten kayıtlı
    users[email] = hash_password(password)
    save_users(users)
    return True


