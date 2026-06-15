import hashlib

MAX_ATTEMPTS = 3

stored_username = "admin"

stored_password_hash = hashlib.sha256(
    "Str0ngP@ssw0rd!".encode()
).hexdigest()

attempts = 0

while attempts < MAX_ATTEMPTS:

    username = input("Enter username: ").strip()
    password = input("Enter password: ").strip()

    if len(username) > 20:
        print("Invalid username length")
        continue

    password_hash = hashlib.sha256(password.encode()).hexdigest()

    if username == stored_username and password_hash == stored_password_hash:
        print("Login successful")
        break

    attempts += 1
    print("Invalid credentials")

if attempts == MAX_ATTEMPTS:
    print("Account locked. Too many failed attempts.")
