import hashlib

users = {}

def register_user(username, email, password):
    if username in users:
        return {"success": False, "message": "Username already exists"}

    password_hash = hashlib.sha256(password.encode()).hexdigest()

    users[username] = {
        "email": email,
        "password": password_hash
    }

    return {"success": True, "message": "User registered successfully"}
