import hashlib
import os
import re

FILE = "users.txt"

# ---------------------------
# Password Strength Check
# ---------------------------
def is_strong(password):
    if (len(password) < 8 or
        not re.search(r"[A-Z]", password) or
        not re.search(r"[a-z]", password) or
        not re.search(r"[0-9]", password)):
        return False
    return True


# ---------------------------
# Generate Salt
# ---------------------------
def generate_salt():
    return os.urandom(16).hex()


# ---------------------------
# Hash Function
# ---------------------------
def hash_password(password, salt):
    return hashlib.sha256((password + salt).encode()).hexdigest()


# ---------------------------
# Register User
# ---------------------------
def register():
    username = input("Enter username: ")
    password = input("Enter password: ")

    if not is_strong(password):
        print("Weak password! Use strong password.")
        return

    salt = generate_salt()
    hashed = hash_password(password, salt)

    with open(FILE, "a") as f:
        f.write(f"{username},{salt},{hashed}\n")

    print("Registration successful!")


# ---------------------------
# Login User
# ---------------------------
def login():
    username = input("Enter username: ")
    password = input("Enter password: ")

    attempts = 3

    with open(FILE, "r") as f:
        users = f.readlines()

    for line in users:
        user, salt, stored_hash = line.strip().split(",")

        if user == username:
            while attempts > 0:
                hashed = hash_password(password, salt)

                if hashed == stored_hash:
                    print("Login successful!")
                    return
                else:
                    attempts -= 1
                    if attempts == 0:
                        print("Account locked!")
                        return
                    print(f"Wrong password! Attempts left: {attempts}")
                    password = input("Re-enter password: ")

    print("User not found!")


# ---------------------------
# Main Menu
# ---------------------------
while True:
    print("\n1. Register\n2. Login\n3. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        register()
    elif choice == "2":
        login()
    elif choice == "3":
        break
    else:
        print("Invalid choice!")