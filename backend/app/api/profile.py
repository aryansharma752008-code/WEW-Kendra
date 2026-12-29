"""Authenticated citizen profile update endpoint."""

from typing import Literal

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_validator
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.api.auth import get_current_user, ProfileResponse
from app.db.database import get_db
from app.db.models import User
from app.services.auth_service import normalize_email


router = APIRouter(prefix="/api", tags=["profile"])


class ProfileUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    full_name: str | None = Field(default=None, min_length=1, max_length=160)
    email: EmailStr | None = None
    phone: str | None = Field(default=None, max_length=30)
    preferred_language: Literal["en", "hi"] | None = None

    @field_validator("full_name")
    @classmethod
    def clean_name(cls, value: str | None) -> str | None:
        if value is None:
            return None
        value = " ".join(value.split())
        if not value:
            raise ValueError("Full name cannot be blank.")
        return value

    @field_validator("phone")
    @classmethod
    def clean_phone(cls, value: str | None) -> str | None:
        return value.strip() if value and value.strip() else None


@router.patch("/profile", response_model=ProfileResponse)
def update_profile(
    payload: ProfileUpdate,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    updates = payload.model_dump(exclude_unset=True)
    if "email" in updates and updates["email"] is not None:
        email = normalize_email(str(updates["email"]))
        existing = db.scalar(select(User).where(User.email == email, User.id != user.id))
        if existing is not None:
            raise HTTPException(status_code=409, detail="An account with this email already exists.")
        updates["email"] = email
    for field, value in updates.items():
        setattr(user, field, value)
    db.commit()
    db.refresh(user)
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
