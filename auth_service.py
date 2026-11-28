import hashlib
import os

USERS_DB = {}

def hash_password(password: str) -> str:
    salt = os.urandom(16).hex()
    digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt.encode("utf-8"), 100_000).hex()
    return f"{salt}${digest}"

def register_user(email: str, password: str) -> dict:
    if not email or "@" not in email:
        raise ValueError("Valid email is required")
    if len(password) < 8:
        raise ValueError("Password must be at least 8 characters")
    if email in USERS_DB:
        raise ValueError("User already exists")
    USERS_DB[email] = hash_password(password)
    return {"email": email, "status": "registered_pending_verification"}
