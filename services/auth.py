from datetime import datetime, timedelta
from jose import jwt, JWTError
from passlib.context import CryptContext
from sqlalchemy.orm import Session
from config import settings
from models.user import User
from models.role import Role
from models.refresh_token import RefreshToken
from utils.hashing import hash_password,verify_password

def create_access_token(data: dict):
    payload = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    payload.update({"exp": expire})
    return jwt.encode(payload, settings.SECRET_KEY, algorithm=settings.ALGORITHM)

def create_refresh_token(data: dict):
    payload = data.copy()
    expire = datetime.utcnow() + timedelta(days=7)
    payload.update({"exp": expire})
    return jwt.encode(payload, settings.SECRET_KEY, algorithm=settings.ALGORITHM)

def register_user(db: Session, username: str, email: str, password: str, role_id: int):
    existing_user = (db.query(User).filter(User.email == email).first())
    if existing_user:
        raise Exception("Email already exists")
    user = User(username=username, email=email, hashed_password=hash_password(password), role_id=role_id)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def login_user(db: Session, email: str, password: str):
    user = (db.query(User).filter(User.email == email).first())
    if not user:
        return None
    if not verify_password(password, user.hashed_password):
        return None
    access_token = (create_access_token({"sub": str(user.id)}))
    refresh_token = (create_refresh_token({"sub": str(user.id)}))
    token_record = RefreshToken(user_id=user.id, token=refresh_token)
    db.add(token_record)
    db.commit()
    return {"access_token": access_token, "refresh_token": refresh_token, "token_type": "bearer"}

def refresh_access_token(db: Session, refresh_token: str):
    try:
        payload = jwt.decode(refresh_token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        user_id = payload.get("sub")
        token_exists = (db.query(RefreshToken).filter(RefreshToken.token == refresh_token).first())
        if not token_exists:
            return None
        return create_access_token({"sub": user_id})
    except JWTError:
        return None