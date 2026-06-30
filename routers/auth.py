from fastapi import APIRouter, Depends, Form, HTTPException, Header, Request
from sqlalchemy.orm import Session
from schemas.auth import RegisterRequest, RefreshTokenRequest
from models.user import User
from models.role import Role
from models.refresh_token import RefreshToken
from database import get_db
from jose import jwt, JWTError
from config import settings
from dependencies.roles import role_required
from services.audit import create_audit_log
from utils.hashing import hash_password, verify_password
from utils.jwt_handler import create_access_token, create_refresh_token, verify_token
from dependencies.auth import get_current_user
from datetime import datetime, timedelta, timezone

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/register")
def register_user(payload: RegisterRequest, db: Session = Depends(get_db)):
    existing = db.query(User).filter(User.email == payload.email).first()
    if existing:
        # FIX: 400 instead of 200 error message
        raise HTTPException(status_code=400, detail="Email already exists")

    # Determine role_id: prefer explicit role_id from payload, otherwise use default role name
    role_id = None
    if getattr(payload, "role_id", None):
        role_obj = db.query(Role).filter(Role.role_id == payload.role_id).first()
        if role_obj:
            role_id = role_obj.role_id
    if role_id is None:
        default_role = db.query(Role).filter(Role.role_name == "EMPLOYEE").first()
        if default_role:
            role_id = default_role.role_id
    if role_id is None:
        raise HTTPException(status_code=400, detail="Role not found")

    user = User(
        first_name=payload.first_name,
        last_name=payload.last_name,
        email=payload.email,
        password=hash_password(payload.password),
        phone_number=payload.phone_number,
        role_id=role_id,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return {
        "message": "User registered successfully",
        "user": {
            "user_id": user.user_id,
            "first_name": user.first_name,
            "last_name": user.last_name,
            "email": user.email,
            "phone_number": user.phone_number,
            "role_id": user.role_id,
            "is_active": user.is_active,
            "created_at": user.created_at,
        },
    }


@router.post("/login")
async def login(
    request: Request,
    username: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db),
):
    # Only expose username and password fields in Swagger login form.
    if not username or not password:
        raise HTTPException(status_code=422, detail="Username and password are required")

    user = db.query(User).filter(User.email == username).first()
    if not user or not verify_password(password, user.password):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    access_token = create_access_token({"user_id": str(user.user_id)})
    refresh_token = create_refresh_token({"user_id": str(user.user_id)})

    expires_at = datetime.now(timezone.utc) + timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS)
    db.add(RefreshToken(user_id=user.user_id, refresh_token=refresh_token, expires_at=expires_at))
    db.commit()

    ip_address = request.client.host if request.client else None
    try:
        create_audit_log(
            db,
            user_id=user.user_id,
            module="Auth",
            activity="Login",
            description=f"User {user.email} logged in",
            ip_address=ip_address,
        )
    except Exception:
        pass

    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "Bearer",
    }


@router.post("/refresh")
def refresh_access_token(payload: RefreshTokenRequest, db: Session = Depends(get_db)):
    try:
        decoded = jwt.decode(
            payload.refresh_token,
            settings.SECRET_KEY,
            algorithms=[settings.ALGORITHM],
        )
        user_id = decoded.get("user_id")
        if not user_id:
            raise HTTPException(status_code=401, detail="Invalid refresh token")
        # FIX: verify token exists in DB
        token_record = db.query(RefreshToken).filter(
            RefreshToken.refresh_token == payload.refresh_token
        ).first()
        if not token_record:
            raise HTTPException(status_code=401, detail="Refresh token revoked")
        # include user info in response
        token_record = db.query(RefreshToken).filter(
            RefreshToken.refresh_token == payload.refresh_token
        ).first()
        user = None
        if token_record:
            user = db.query(User).filter(User.user_id == token_record.user_id).first()
        return {
            "access_token": create_access_token({"user_id": user_id}),
            "user": {
                "user_id": user.user_id if user else None,
                "first_name": user.first_name if user else None,
                "last_name": user.last_name if user else None,
                "email": user.email if user else None,
                "role_id": user.role_id if user else None,
            },
        }
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid refresh token")


@router.post("/logout")
def logout_user(
    payload: RefreshTokenRequest,
    db: Session = Depends(get_db),
    authorization: str | None = Header(None, alias="Authorization"),
):
    """
    Revoke a refresh token. If an access token is provided in the `Authorization` header
    it will be decoded to identify the user; otherwise the refresh token will be
    looked up directly. This avoids failing when the access token is missing or expired.
    """
    user = None
    if authorization and authorization.startswith("Bearer "):
        access_token = authorization.split(" ", 1)[1]
        decoded = verify_token(access_token)
        if decoded:
            user = db.query(User).filter(User.user_id == decoded.get("user_id")).first()

    # Build base query: look up refresh token that is not yet revoked
    query = db.query(RefreshToken).filter(
        RefreshToken.refresh_token == payload.refresh_token,
        RefreshToken.is_revoked == False,
    )
    if user:
        query = query.filter(RefreshToken.user_id == user.user_id)

    token_record = query.first()

    if not token_record:
        raise HTTPException(status_code=404, detail="Refresh token not found")

    token_record.is_revoked = True
    db.commit()

    resp = {
        "message": "Logged out successfully",
        "revoked_token": payload.refresh_token,
    }
    if user:
        resp["user"] = {
            "user_id": user.user_id,
            "email": user.email,
            "first_name": user.first_name,
            "last_name": user.last_name,
        }
    else:
        # include owner of the refresh token when available
        owner = db.query(User).filter(User.user_id == token_record.user_id).first()
        if owner:
            resp["user"] = {
                "user_id": owner.user_id,
                "email": owner.email,
                "first_name": owner.first_name,
                "last_name": owner.last_name,
            }

    return resp