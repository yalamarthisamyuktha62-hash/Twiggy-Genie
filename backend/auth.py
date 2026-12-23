import hashlib
import secrets

users = []


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def register_user(name, email, password):
    for user in users:
        if user["email"] == email:
            return {"message": "Email already registered"}

    user = {
        "id": len(users) + 1,
        "name": name,
        "email": email,
        "password": hash_password(password),
        "token": secrets.token_hex(16)
    }

    users.append(user)

    return {
        "message": "Registration successful",
        "user_id": user["id"],
        "name": user["name"],
        "token": user["token"]
    }


def login_user(email, password):
    hashed = hash_password(password)

    for user in users:
        if user["email"] == email and user["password"] == hashed:
            return {
                "message": "Login successful",
                "user_id": user["id"],
                "name": user["name"],
                "token": user["token"]
            }

    return {"message": "Invalid email or password"}


def get_profile(user_id):
    for user in users:
        if user["id"] == user_id:
            return {
                "id": user["id"],
                "name": user["name"],
                "email": user["email"]
            }

    return {"message": "User not found"}