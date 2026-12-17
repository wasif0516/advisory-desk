from dotenv import load_dotenv
from datetime import datetime, timedelta, timezone
from jose import  jwt, JWTError
from passlib.context import CryptContext
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError

from app.core.config import Settings
load_dotenv()

ALGORITHM = Settings.ALGORITHM
pwd_context= PasswordHasher()
# CryptContext(schemes=["bcrypt"], deprecated = "auto")

def hash_password(password:str) -> str:
    return pwd_context.hash(password)

def verify_password(password :str, hashed : str)-> bool:
    try:
        return pwd_context.verify(hashed, password)
    except VerifyMismatchError:
        return False
def create_access_token(subject: str) -> str:
    expire = datetime.now(timezone.utc)+timedelta(minutes= 30)
    payload = {"sub": subject, "exp": expire}
    return jwt.encode(payload, Settings.SECRET_KEY, algorithm=Settings.ALGORITHM)


def decode_access_token(token: str) -> dict | None:
    try:
        return jwt.decode(token, Settings.SECRET_KEY, algorithms=[Settings.ALGORITHM])
    except jwt.JWTError:
        return None


