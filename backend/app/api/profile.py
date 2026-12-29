"""Authenticated citizen profile update endpoint."""

from typing import Literal

from fastapi import APIRouter, Depends, HTTPException
from fastapi import status
from geoalchemy2.elements import WKTElement
from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_validator
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.api.auth import get_current_user, ProfileResponse
from app.db.database import get_db
from app.db.models import Location, User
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


class SavedLocationInput(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str = Field(min_length=1, max_length=200)
    state: str | None = Field(default=None, max_length=120)
    district: str | None = Field(default=None, max_length=120)
    timezone: str | None = Field(default=None, max_length=80)
    latitude: float = Field(ge=-90, le=90, allow_inf_nan=False)
    longitude: float = Field(ge=-180, le=180, allow_inf_nan=False)

    @field_validator("name", "state", "district", "timezone")
    @classmethod
    def clean_optional_strings(cls, value: str | None) -> str | None:
        if value is None:
            return None
        value = " ".join(value.split())
        if not value:
            raise ValueError("Text fields cannot be blank.")
        return value


class SavedLocationOutput(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    state: str | None
    district: str | None
    timezone: str | None
    latitude: float
    longitude: float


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


@router.get("/profile/locations", response_model=list[SavedLocationOutput])
def list_saved_locations(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return db.scalars(
        select(Location).where(Location.user_id == user.id).order_by(Location.id)
    ).all()


@router.post(
    "/profile/locations",
    response_model=SavedLocationOutput,
    status_code=status.HTTP_201_CREATED,
)
def create_saved_location(
    payload: SavedLocationInput,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if len(user.locations) >= 20:
        raise HTTPException(status_code=409, detail="A maximum of 20 locations can be saved.")
    duplicate = db.scalar(
        select(Location).where(
            Location.user_id == user.id,
            Location.name == payload.name,
            Location.latitude == payload.latitude,
            Location.longitude == payload.longitude,
        )
    )
    if duplicate is not None:
        raise HTTPException(status_code=409, detail="This location is already saved.")
    location = Location(
        user_id=user.id,
        name=payload.name,
        state=payload.state,
        district=payload.district,
        timezone=payload.timezone,
        latitude=payload.latitude,
        longitude=payload.longitude,
        geom=WKTElement(f"POINT({payload.longitude} {payload.latitude})", srid=4326),
    )
    db.add(location)
    db.commit()
    db.refresh(location)
    return location


@router.delete("/profile/locations/{location_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_saved_location(
    location_id: int,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    location = db.scalar(
        select(Location).where(Location.id == location_id, Location.user_id == user.id)
    )
    if location is None:
        raise HTTPException(status_code=404, detail="Saved location not found.")
    db.delete(location)
    db.commit()
