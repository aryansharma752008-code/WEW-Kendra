"""Citizen registration, login, logout, and authenticated session endpoints."""

from collections import defaultdict, deque
from datetime import datetime, timezone
import time
from typing import Literal

from fastapi import APIRouter, Depends, Header, HTTPException, Request, status
from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_validator
from sqlalchemy import select, update
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.db.models import AuthSession, User
from app.services.auth_service import (
    hash_password,
    hash_session_token,
    new_session_token,
    normalize_email,
    session_expiry,
    verify_password,
)


router = APIRouter(prefix="/api/auth", tags=["auth"])
_failed_logins: dict[str, deque[float]] = defaultdict(deque)
_FAILURE_WINDOW_SECONDS = 10 * 60
_MAX_FAILURES = 5


class RegisterRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    full_name: str = Field(min_length=1, max_length=160)
    email: EmailStr
    password: str = Field(min_length=12, max_length=128)
    phone: str | None = Field(default=None, max_length=30)
    preferred_language: Literal["en", "hi"] = "en"

    @field_validator("full_name")
    @classmethod
    def clean_name(cls, value: str) -> str:
        value = " ".join(value.split())
        if not value:
            raise ValueError("Full name cannot be blank.")
        return value

    @field_validator("phone")
    @classmethod
    def clean_phone(cls, value: str | None) -> str | None:
        return value.strip() if value and value.strip() else None


class LoginRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    email: EmailStr
    password: str = Field(min_length=1, max_length=128)


class ChangePasswordRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    current_password: str = Field(min_length=1, max_length=128)
    new_password: str = Field(min_length=12, max_length=128)


class ProfileResponse(BaseModel):
    id: int
    full_name: str | None
    email: str
    phone: str | None
    preferred_language: str
    account_status: str
    created_at: datetime
    updated_at: datetime


class AuthResponse(BaseModel):
    access_token: str
    token_type: Literal["bearer"] = "bearer"
    expires_at: datetime
    user: ProfileResponse


def _profile(user: User) -> ProfileResponse:
    return ProfileResponse(
        id=user.id,
        full_name=user.full_name,
        email=user.email,
        phone=user.phone,
        preferred_language=user.preferred_language,
        account_status=user.account_status,
        created_at=user.created_at,
        updated_at=user.updated_at,
    )


def get_current_user(
    authorization: str | None = Header(default=None),
    db: Session = Depends(get_db),
) -> User:
    if not authorization or not authorization.lower().startswith("bearer "):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Authentication required.")
    raw_token = authorization[7:].strip()
    if not raw_token:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Authentication required.")

    now = datetime.now(timezone.utc)
    session = db.scalar(
        select(AuthSession).where(
            AuthSession.token_hash == hash_session_token(raw_token),
            AuthSession.revoked_at.is_(None),
        )
    )
    expires_at = session.expires_at if session else None
    if expires_at is not None and expires_at.tzinfo is None:
        expires_at = expires_at.replace(tzinfo=timezone.utc)
    if session is None or expires_at <= now or session.user.account_status != "active":
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid or expired session.")
    session.last_seen_at = now
    db.commit()
    return session.user


def _rate_key(request: Request, email: str) -> str:
    host = request.client.host if request.client else "unknown"
    return f"{host}:{email}"


def _is_throttled(key: str) -> bool:
    now = time.monotonic()
    attempts = _failed_logins[key]
    while attempts and now - attempts[0] > _FAILURE_WINDOW_SECONDS:
        attempts.popleft()
    return len(attempts) >= _MAX_FAILURES


def _record_failure(key: str) -> None:
    _failed_logins[key].append(time.monotonic())


@router.post("/register", response_model=ProfileResponse, status_code=201)
def register(request: RegisterRequest, db: Session = Depends(get_db)):
    email = normalize_email(str(request.email))
    if db.scalar(select(User).where(User.email == email)) is not None:
        raise HTTPException(status_code=409, detail="An account with this email already exists.")
    try:
        password_hash = hash_password(request.password)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    user = User(
        email=email,
        password_hash=password_hash,
        full_name=request.full_name,
        phone=request.phone,
        preferred_language=request.preferred_language,
        account_status="active",
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return _profile(user)


@router.post("/login", response_model=AuthResponse)
def login(request: Request, payload: LoginRequest, db: Session = Depends(get_db)):
    email = normalize_email(str(payload.email))
    key = _rate_key(request, email)
    if _is_throttled(key):
        raise HTTPException(status_code=429, detail="Too many login attempts. Try again later.")

    user = db.scalar(select(User).where(User.email == email))
    if user is None or not verify_password(payload.password, user.password_hash) or user.account_status != "active":
        _record_failure(key)
        raise HTTPException(status_code=401, detail="Invalid email or password.")

    _failed_logins.pop(key, None)
    raw_token, token_hash = new_session_token()
    expires_at = session_expiry()
    db.add(AuthSession(user_id=user.id, token_hash=token_hash, expires_at=expires_at))
    db.commit()
    return AuthResponse(access_token=raw_token, expires_at=expires_at, user=_profile(user))


@router.post("/logout", status_code=204)
def logout(
    authorization: str | None = Header(default=None),
    db: Session = Depends(get_db),
):
    if not authorization or not authorization.lower().startswith("bearer "):
        raise HTTPException(status_code=401, detail="Authentication required.")
    raw_token = authorization[7:].strip()
    session = db.scalar(select(AuthSession).where(AuthSession.token_hash == hash_session_token(raw_token)))
    if session is None or session.revoked_at is not None:
        raise HTTPException(status_code=401, detail="Invalid or expired session.")
    session.revoked_at = datetime.now(timezone.utc)
    db.commit()


@router.post("/change-password", status_code=204)
def change_password(
    payload: ChangePasswordRequest,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if not verify_password(payload.current_password, user.password_hash):
        raise HTTPException(status_code=403, detail="Current password is incorrect.")
    if payload.current_password == payload.new_password:
        raise HTTPException(status_code=422, detail="New password must be different from the current password.")
    try:
        user.password_hash = hash_password(payload.new_password)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    now = datetime.now(timezone.utc)
    db.execute(
        update(AuthSession)
        .where(AuthSession.user_id == user.id, AuthSession.revoked_at.is_(None))
        .values(revoked_at=now)
    )
    db.commit()


@router.get("/me", response_model=ProfileResponse)
def me(user: User = Depends(get_current_user)):
    return _profile(user)
