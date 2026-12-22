import os
from datetime import datetime, timedelta, timezone

import jwt
from pwdlib import PasswordHash

# значение по умолчанию только для учебного запуска
SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key-change-me-please-32-bytes")
ALGORITHM = "HS256"
TOKEN_MINUTES = 30
password_hash = PasswordHash.recommended()  # Argon2


def get_password_hash(password: str) -> str:
    return password_hash.hash(password)


def verify_password(password: str, hashed: str) -> bool:
    return password_hash.verify(password, hashed)


def create_access_token(username: str) -> str:
    expire = datetime.now(timezone.utc) + timedelta(minutes=TOKEN_MINUTES)
    return jwt.encode({"sub": username, "exp": expire}, SECRET_KEY, algorithm=ALGORITHM)
